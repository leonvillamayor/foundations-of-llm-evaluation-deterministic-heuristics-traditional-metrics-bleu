def execution_eval(code: str, tests: list[Callable], timeout_ms: int = 2000) -> float:
    """Devuelve proporción de tests passed para code candidato."""
    sandbox = {"__name__": "__eval__"}
    try:
        exec(code, sandbox, timeout=timeout_ms/1000)  # ¡usar sandbox real en prod!
        return sum(t(sandbox) for t in tests) / len(tests)
    except Exception:
        return 0.0