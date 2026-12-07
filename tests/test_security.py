from crypto_trading.security import redact_secrets, AuditLog, RateLimiter

def test_redact():
    text = "sk-abc123def456ghi789jkl012mno345pqr678 stu bot123456:ABCDefGHIjklMNOpqrsTUVwxyz1234567890"
    redacted = redact_secrets(text)
    assert "sk-" not in redacted or "***" in redacted
    assert "bot" not in redacted or "***" in redacted

def test_audit():
    log = AuditLog()
    h = log.log({"test": "v125"})
    assert len(h) == 64
    assert log.merkle_root() != "empty"

def test_limiter():
    lim = RateLimiter(capacity=1, refill_rate=0)
    assert lim.allow()
    assert not lim.allow()
