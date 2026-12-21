<?php
declare(strict_types=1);

/**
 * Geo-routed payment channel client for pay-streamware-pl -> https://api.prototypowanie.pl.
 */
final class PayChannelRouter
{
    public const CHANNEL_ID = 'pay-streamware-pl';
    public const DEFAULT_ROUTER_URL = 'https://api.prototypowanie.pl';
    private const EU = ['AT','BE','BG','HR','CY','CZ','DK','EE','FI','FR','DE','GR','HU','IE','IT','LV','LT','LU','MT','NL','PT','RO','SK','SI','ES','SE'];

    public static function resolve(string $country = 'PL', string $mode = 'subscription', string $currency = 'PLN'): array
    {
        $cc = strtoupper(trim($country)) ?: 'PL';
        $normMode = $mode === 'subscription' ? 'subscription' : 'payment';
        if ($cc === 'PL') {
            return [
                'channel_id' => self::CHANNEL_ID,
                'region' => 'PL',
                'billing_entity' => 'prototypowanie.pl',
                'gateway_url' => self::DEFAULT_ROUTER_URL,
                'currency' => strtoupper($currency ?: 'PLN'),
                'vat_bps' => 2300,
                'provider_order' => $normMode === 'subscription'
                    ? ['stripe', 'przelewy24', 'tpay', 'payu', 'bank_transfer']
                    : ['przelewy24', 'tpay', 'payu', 'stripe', 'bank_transfer'],
            ];
        }
        $region = in_array($cc, self::EU, true) ? 'EU' : 'GLOBAL';
        return [
            'channel_id' => self::CHANNEL_ID,
            'region' => $region,
            'billing_entity' => $region === 'EU' ? 'prototypowanie.pl (EU)' : 'prototypowanie.pl (Global)',
            'gateway_url' => self::DEFAULT_ROUTER_URL,
            'currency' => strtoupper($currency ?: ($region === 'EU' ? 'EUR' : 'USD')),
            'vat_bps' => 0,
            'provider_order' => ['stripe', 'paypal', 'bank_transfer'],
        ];
    }

    public static function sign(string $timestamp, string $rawBody, string $secret): string
    {
        if ($secret === '') {
            throw new RuntimeException('PAY_CHANNEL_SECRET is required (fail-closed)', 422);
        }
        return hash_hmac('sha256', $timestamp . '.' . $rawBody, $secret);
    }
}
