<?php
declare(strict_types=1);
// Only serve via the production origin. No database or external form processor.
header('Content-Type: application/json; charset=utf-8');
header('Cache-Control: no-store');
header('X-Robots-Tag: noindex');
function finishRequest(int $status): void {
    http_response_code($status);
    echo json_encode(['sent' => $status === 200]);
    exit;
}
if (($_SERVER['REQUEST_METHOD'] ?? '') !== 'POST') finishRequest(405);
if (($_SERVER['HTTP_ORIGIN'] ?? '') !== 'https://cedrumo.com'
    || ($_SERVER['HTTP_HOST'] ?? '') !== 'cedrumo.com') finishRequest(403);
if (strtolower(trim(explode(';', $_SERVER['CONTENT_TYPE'] ?? '')[0])) !== 'application/json') finishRequest(415);
$raw = file_get_contents('php://input', false, null, 0, 16385);
if (!$raw || strlen($raw) > 16384) finishRequest(413);
$data = json_decode($raw, true, 4);
if (!is_array($data) || ($data['website'] ?? null) !== '' || ($data['read'] ?? '') !== 'yes') finishRequest(422);
$limits = ['company'=>120, 'name'=>100, 'town'=>100, 'email'=>180, 'tel'=>40, 'message'=>2400];
foreach ($limits as $key=>$limit) {
    $value = $data[$key] ?? '';
    if (!is_string($value) || ($key !== 'tel' && trim($value) === '')
        || preg_match('/[\x00-\x08\x0B\x0C\x0E-\x1F\x7F]/', $value)
        || ($key !== 'message' && preg_match('/[\r\n]/', $value))
        || preg_match_all('/./us', $value) > $limit) finishRequest(422);
    $data[$key] = trim($value);
}
$formats = ['Banner','Region','Kategorie','Premium','Saison','Angebot / Event','Exklusiv','Gestaltung','help'=>'Beratung'];
if (!filter_var($data['email'], FILTER_VALIDATE_EMAIL)
    || !in_array($data['lang'] ?? '', ['de','es','en'], true)
    || !is_string($data['format'] ?? null) || !isset($formats[$data['format']])) finishRequest(422);

// Keep only short-lived counters. No enquiry contents or raw IP addresses on disk.
function throttle(): void {
    $file = sys_get_temp_dir().'/mola-'.hash('sha256',__DIR__).'.limits';
    $handle = @fopen($file, 'c+');
    if (!$handle || !flock($handle, LOCK_EX)) finishRequest(503);
    $bucket = intdiv(time(),600);
    $state = json_decode(stream_get_contents($handle),true);
    if (($state['period'] ?? null) !== $bucket) {
        $state = ['period'=>$bucket,'salt'=>bin2hex(random_bytes(16)),'total'=>0,'ips'=>[]];
    }
    $key = hash_hmac('sha256', $_SERVER['REMOTE_ADDR'] ?? '', $state['salt']);
    $n = $state['ips'][$key] ?? 0;
    if ($n >= 4 || $state['total'] >= 60) finishRequest(429);
    $state['ips'][$key] = $n+1;
    $state['total']++;
    rewind($handle);
    if (!ftruncate($handle,0) || !fwrite($handle,json_encode($state))) finishRequest(503);
    fclose($handle);
}
throttle();
$to = 'info@cedrumo.com';
$lines = ['MOLA Mallorca · '.strtoupper($data['lang']), 'Format: '.$formats[$data['format']]];
foreach ($limits as $key=>$limit) $lines[] = $key.': '.$data[$key];
$headers = ['From: MOLA Mallorca <info@cedrumo.com>', 'Reply-To: '.$data['email'],
            'MIME-Version: 1.0','Content-Type: text/plain; charset=UTF-8','Content-Transfer-Encoding: base64'];
$message = chunk_split(base64_encode(implode("\r\n",$lines)));
$ok = function_exists('mail') && @mail($to, 'MOLA Mallorca - Partneranfrage', $message, implode("\r\n", $headers));
finishRequest($ok ? 200 : 503);
