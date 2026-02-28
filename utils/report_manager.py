"""
utils/report_manager.py
Gestor simple de reportes en JSON y HTML para los resultados de pruebas.
"""
import json
import os
from datetime import datetime


class ReportManager:
    """Acumula resultados de pruebas y genera un reporte HTML."""

    def __init__(self):
        self.results = []
        self.start_time = datetime.now()
        self.report_dir = "reports"
        os.makedirs(self.report_dir, exist_ok=True)

    def add_result(self, test_name, status, details="", duration=0):
        self.results.append({
            "test": test_name,
            "status": status,           # PASS | FAIL | ERROR
            "details": details,
            "duration": f"{duration:.2f}s",
            "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        })

    def save(self):
        self._save_json()
        self._save_html()

    def _save_json(self):
        path = os.path.join(self.report_dir, "test_results.json")
        with open(path, "w", encoding="utf-8") as f:
            json.dump({"results": self.results, "summary": self._summary()}, f, indent=2, ensure_ascii=False)

    def _summary(self):
        total = len(self.results)
        passed = sum(1 for r in self.results if r["status"] == "PASS")
        failed = total - passed
        return {"total": total, "passed": passed, "failed": failed}

    def _save_html(self):
        summary = self._summary()
        rows = ""
        for r in self.results:
            color = "#28a745" if r["status"] == "PASS" else "#dc3545"
            icon  = "✅" if r["status"] == "PASS" else "❌"
            rows += f"""
            <tr>
                <td>{r['timestamp']}</td>
                <td>{r['test']}</td>
                <td style="color:{color}; font-weight:bold;">{icon} {r['status']}</td>
                <td>{r['duration']}</td>
                <td>{r['details']}</td>
            </tr>"""

        html = f"""<!DOCTYPE html>
<html lang="es">
<head>
    <meta charset="UTF-8"/>
    <title>Reporte de Pruebas - Automation Exercise</title>
    <style>
        body {{font-family:Arial,sans-serif; margin:30px; background:#f5f5f5;}}
        h1 {{color:#333;}}
        .summary {{display:flex; gap:20px; margin-bottom:20px;}}
        .card {{background:#fff; border-radius:8px; padding:20px 30px; box-shadow:0 2px 4px rgba(0,0,0,.1); text-align:center;}}
        .card h2 {{margin:0; font-size:2em;}}
        .card p  {{margin:4px 0 0; color:#666;}}
        .pass {{color:#28a745;}} .fail {{color:#dc3545;}} .total {{color:#007bff;}}
        table {{width:100%; border-collapse:collapse; background:#fff; border-radius:8px; overflow:hidden; box-shadow:0 2px 4px rgba(0,0,0,.1);}}
        th {{background:#343a40; color:#fff; padding:12px; text-align:left;}}
        td {{padding:10px 12px; border-bottom:1px solid #dee2e6;}}
        tr:hover {{background:#f8f9fa;}}
    </style>
</head>
<body>
    <h1>📋 Reporte de Pruebas Automatizadas</h1>
    <p><strong>Sitio:</strong> https://automationexercise.com &nbsp;|&nbsp;
       <strong>Generado:</strong> {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}</p>

    <div class="summary">
        <div class="card"><h2 class="total">{summary['total']}</h2><p>Total</p></div>
        <div class="card"><h2 class="pass">{summary['passed']}</h2><p>Passed ✅</p></div>
        <div class="card"><h2 class="fail">{summary['failed']}</h2><p>Failed ❌</p></div>
    </div>

    <table>
        <tr><th>Timestamp</th><th>Caso de Prueba</th><th>Resultado</th><th>Duración</th><th>Detalles</th></tr>
        {rows}
    </table>
</body>
</html>"""
        path = os.path.join(self.report_dir, "test_report.html")
        with open(path, "w", encoding="utf-8") as f:
            f.write(html)
        print(f"\n📄 Reporte generado: {path}")
