#!/usr/bin/env python3
"""Calculadora de banco de horas (CLI).

Permite calcular saldo diário/mensal considerando:
- Carga horária prevista (ex.: 8h)
- Horas trabalhadas no dia
- Intervalo intrajornada

Saída em formato HH:MM com sinal para saldo.
"""

from __future__ import annotations

from dataclasses import dataclass


MINUTOS_DIA = 24 * 60


def parse_hhmm(valor: str) -> int:
    """Converte string HH:MM para minutos.

    Aceita horas >= 0. Ex.: "08:30" -> 510.
    """
    texto = valor.strip()
    if ":" not in texto:
        raise ValueError("Formato inválido. Use HH:MM.")

    h_str, m_str = texto.split(":", 1)
    if not (h_str.isdigit() and m_str.isdigit()):
        raise ValueError("Use apenas números em HH:MM.")

    horas = int(h_str)
    minutos = int(m_str)

    if minutos < 0 or minutos > 59:
        raise ValueError("Minutos devem estar entre 00 e 59.")
    if horas < 0:
        raise ValueError("Horas não podem ser negativas.")

    total = horas * 60 + minutos
    if total > MINUTOS_DIA:
        raise ValueError("Valor excede 24 horas.")
    return total


def minutos_para_hhmm(minutos: int, com_sinal: bool = False) -> str:
    """Converte minutos para HH:MM.

    Se com_sinal=True, retorna +HH:MM ou -HH:MM para valores positivos/negativos.
    """
    sinal = ""
    valor = minutos
    if com_sinal:
        if minutos > 0:
            sinal = "+"
        elif minutos < 0:
            sinal = "-"
        valor = abs(minutos)

    horas, mins = divmod(valor, 60)
    return f"{sinal}{horas:02d}:{mins:02d}"


@dataclass(frozen=True)
class ResultadoDia:
    previsto_min: int
    trabalhado_min: int
    saldo_min: int



def calcular_dia(entrada: str, saida: str, intervalo: str, carga_prevista: str) -> ResultadoDia:
    """Calcula saldo de banco de horas de um dia.

    Fórmula: (saída - entrada - intervalo) - carga_prevista
    """
    entrada_min = parse_hhmm(entrada)
    saida_min = parse_hhmm(saida)
    intervalo_min = parse_hhmm(intervalo)
    previsto_min = parse_hhmm(carga_prevista)

    if saida_min < entrada_min:
        raise ValueError("Horário de saída deve ser maior que o de entrada.")

    bruto = saida_min - entrada_min
    trabalhado = bruto - intervalo_min

    if trabalhado < 0:
        raise ValueError("Intervalo maior que o tempo total entre entrada e saída.")

    saldo = trabalhado - previsto_min
    return ResultadoDia(previsto_min=previsto_min, trabalhado_min=trabalhado, saldo_min=saldo)



def calcular_periodo(saldos_min: list[int]) -> int:
    """Soma saldos diários em minutos."""
    return sum(saldos_min)



def _ler_campo(rotulo: str) -> str:
    return input(rotulo).strip()



def main() -> None:
    print("=== Calculadora de Banco de Horas ===")
    print("Digite horários no formato HH:MM")

    dias = int(_ler_campo("Quantos dias deseja calcular? "))
    if dias <= 0:
        raise ValueError("A quantidade de dias deve ser maior que zero.")

    saldos: list[int] = []

    for i in range(1, dias + 1):
        print(f"\nDia {i}")
        entrada = _ler_campo("Entrada.............: ")
        saida = _ler_campo("Saída...............: ")
        intervalo = _ler_campo("Intervalo (HH:MM)...: ")
        carga = _ler_campo("Carga prevista......: ")

        resultado = calcular_dia(entrada, saida, intervalo, carga)
        saldos.append(resultado.saldo_min)

        print("Resumo do dia:")
        print(f"- Trabalhado: {minutos_para_hhmm(resultado.trabalhado_min)}")
        print(f"- Previsto..: {minutos_para_hhmm(resultado.previsto_min)}")
        print(f"- Saldo.....: {minutos_para_hhmm(resultado.saldo_min, com_sinal=True)}")

    total = calcular_periodo(saldos)
    print("\n=== Resumo do período ===")
    print(f"Saldo acumulado: {minutos_para_hhmm(total, com_sinal=True)}")


if __name__ == "__main__":
    main()
