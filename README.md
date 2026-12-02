# openvps-ssl-expiry

أداة بسيطة تفحص تاريخ انتهاء شهادة SSL/TLS لأي دومين، وترجع كود خروج 1 لو الشهادة قربت تنتهي أو منتهية أو ما اتفحصتش. بايثون 3 بدون مكتبات.

A small checker for TLS certificate expiry. Pure Python 3, no dependencies. Exits with code 1 if any certificate is expired, close to expiry, or can't be checked.

## التثبيت / Install

```bash
git clone https://github.com/OpenVPS/openvps-ssl-expiry.git
cd openvps-ssl-expiry
```

## الاستخدام / Usage

```bash
python3 ssl_expiry.py openvps.dev example.com:443
python3 ssl_expiry.py --warn 30 mysite.com
```

مثال / Example:

```
OK   openvps.dev expires 2027-02-10 (70 days)
WARN mysite.com expires 2026-12-20 (18 days)
```

## التشغيل اليومي / Daily cron

```bash
0 8 * * * python3 /opt/openvps-ssl-expiry/ssl_expiry.py --warn 21 mysite.com || echo "SSL warning" | mail -s "SSL expiry" you@example.com
```

## الترخيص / License

MIT
