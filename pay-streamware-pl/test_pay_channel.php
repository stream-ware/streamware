<?php
declare(strict_types=1);

require_once __DIR__ . '/router.php';

$doc = json_decode((string)file_get_contents(__DIR__ . '/channel.json'), true);
if (!is_array($doc) || ($doc['channel_id'] ?? '') !== 'pay-streamware-pl') {
    fwrite(STDERR, "FAIL: invalid channel.json\n");
    exit(1);
}
$pl = PayChannelRouter::resolve('PL', 'subscription', 'PLN');
$us = PayChannelRouter::resolve('US', 'payment', 'USD');
if ($pl['region'] !== 'PL' || $pl['vat_bps'] !== 2300 || $us['region'] !== 'GLOBAL') {
    fwrite(STDERR, "FAIL: unexpected geo route\n");
    exit(1);
}
$sig = PayChannelRouter::sign('1700000000', '{"ok":true}', 'secret_123');
if (strlen($sig) !== 64) {
    fwrite(STDERR, "FAIL: invalid hmac\n");
    exit(1);
}
$failClosed = false;
try {
    PayChannelRouter::sign('1700000000', '{}', '');
} catch (RuntimeException $e) {
    $failClosed = $e->getCode() === 422;
}
if (!$failClosed) {
    fwrite(STDERR, "FAIL: empty secret did not fail closed\n");
    exit(1);
}
echo "PASS: pay-streamware-pl channel & geo-router\n";
