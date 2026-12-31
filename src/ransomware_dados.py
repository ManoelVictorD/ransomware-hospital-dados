"""Estatística reproduzível de incidentes hospitalares públicos."""
from __future__ import annotations

import statistics


def avaliar(dados: dict) -> dict:
    """Compara parada e restauração; campo não divulgado nunca vira zero."""
    casos = dados.get("casos") or []
    if not isinstance(casos, list) or not casos:
        return {"ok": False, "erro": "Informe ao menos um caso.", "vazio": True}
    paradas = [float(c["dias_parada"]) for c in casos
               if isinstance(c, dict) and c.get("dias_parada") is not None]
    com_backup = [c for c in casos if isinstance(c, dict) and c.get("backup")]
    sem_vazamento = [c for c in casos
                     if isinstance(c, dict) and c.get("vazamento") is False]
    nao_divulgado = sum(1 for c in casos if isinstance(c, dict)
                        and c.get("dias_parada") is None)
    return {
        "ok": True, "casos": len(casos),
        "parada_media_dias": round(statistics.mean(paradas), 2) if paradas else None,
        "parada_mediana_dias": statistics.median(paradas) if paradas else None,
        "parada_max_dias": max(paradas) if paradas else None,
        "restaurados_por_backup": len(com_backup),
        "sem_vazamento": len(sem_vazamento),
        "parada_nao_divulgada": nao_divulgado,
        "leitura": "Parada sem vazamento também é impacto assistencial.",
    }
