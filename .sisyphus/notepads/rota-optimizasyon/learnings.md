- Evidence files for task checks were stored under `.sisyphus/evidence/` and compile output was empty on success.
- Nearest Neighbor seçiminde `(mesafe, şehir_adi)` tuple sıralaması eşitlikleri doğal olarak alfabetik çözüyor.
- Scope Fidelity Check F4: proje kökünde ana dosyalar `route_optimization.py`, `README.md`, `requirements.txt`, `rota_gorsel.png`; `.venv` ve `__pycache__` kapsam dışı ortam/çıktı klasörleri.
- `.venv/bin/python route_optimization.py` is the canonical run command for this task.
- `nearest_neighbor_route` now raises a Turkish `ValueError` when a delivery is unreachable, and `main()` still prints partial progress.
## F1 re-run audit - 2026-05-09
- APPROVE: required evidence files present; route_optimization.py contains Dijkstra, nearest neighbor, main, draw_graph; requirements.txt only matplotlib; README is Turkish with required headings, real-map note, and venv commands; rota_gorsel.png is non-empty; .venv/bin/python route_optimization.py runs successfully.
- Note: lsp_diagnostics could not run because basedpyright-langserver is not installed; py_compile and runtime execution passed.

