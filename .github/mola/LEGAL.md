# Legal pages · 28 December 2026

Maintain the three provider notices in de/impressum, en/legal and es/aviso-legal. The contact form uses assets/legal/contact.js with kontakt/submit.php on the same origin. It sends minimal general enquiries separately from the MOLA partner form. The production CSP disables native form submission, so retain the JSON handler, disabled initial button and email fallback. Do not send form contents to analytics.

Maintain Cigar Collection privacy pages at de/privacy, en/privacy and es/privacidad. Maintain MOLA privacy at MOLA/privacy/{de,en,es} directly. The app sections use the public app notices from mola-ampel, assets/legal/datenschutz_oeffentlich*.txt, version 28 December 2026. Reconcile notices when changing ad distribution, stores, service providers or retention. The review link hosted on Firebase is managed in the MOLA app project. Do not deploy the hosting tree of either app with this site.

Release only the nine HTML files, assets/legal/info.css, assets/legal/contact.js and kontakt/submit.php under /Website. Preserve app/, MOLA/contact.php and .htaccess. Restore previous nine pages from backup before removing any new dependencies. Do not mirror the older public main branch.
