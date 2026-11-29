def pytest_html_report_title(report):
    report.title = "Proyecto Final – Automation Testing"


def pytest_html_results_summary(prefix, summary, postfix):
    prefix.extend(["<p>Suite UI (SauceDemo) + API (JSONPlaceholder)</p>"])
