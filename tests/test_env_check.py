from sidecar.service import env_check
from sidecar.service.env_check import EnvCheckResult


def test_report_is_safe_for_legacy_windows_consoles():
    result = EnvCheckResult(info={"Platform": "Windows"})
    result.add_warning("limited access")

    report = result.report()

    report.encode("cp1252")
    assert "WARNING: limited access" in report
    assert "Result: PASS" in report


def test_missing_uiautomation_points_to_hermes_pm_setup(monkeypatch):
    monkeypatch.setattr(env_check.platform, "system", lambda: "Windows")
    monkeypatch.setattr(env_check.importlib.util, "find_spec", lambda _name: None)

    result = env_check.check_environment()

    assert not result.is_ok
    assert any("hermes heaw setup" in err and "hermes pm repair" in err for err in result.errors)
    assert all("pip install" not in err for err in result.errors)
