"""
Лабораторна робота № 2. Модуль 2.
Побітове упакування, модифікація та розпакування апаратного 16-бітного регістра (Варіант 1).
Освітній компонент: Програмування на Python.
"""

import sys

# Бітові маски та позиційні зсуви для 16-бітного регістра (Варіант 1)
IRQ_EN_SHIFT = 15
IRQ_EN_MASK = 0x1        # 1 біт (0..1)

SYS_CLK_SHIFT = 10
SYS_CLK_MASK = 0x1F      # 5 біт (0..31)

ADC_VAL_SHIFT = 4
ADC_VAL_MASK = 0x3F      # 6 біт (0..63)

DEV_ID_SHIFT = 0
DEV_ID_MASK = 0x0F       # 4 біти (0..15)


def pack_telemetry_register(irq_en: bool, sys_clk: int, adc_val: int, dev_id: int) -> int:
    """
    Упаковує параметри у єдиний 16-бітний цілочисельний регістр за допомогою
    операцій бітового зсуву (<<) та побитового логічного АБО (|).
    """
    if not (0 <= sys_clk <= 31):
        raise ValueError(f"SYS_CLK виходить за межі 5 біт (0..31): {sys_clk}")
    if not (0 <= adc_val <= 63):
        raise ValueError(f"ADC_VAL виходить за межі 6 біт (0..63): {adc_val}")
    if not (0 <= dev_id <= 15):
        raise ValueError(f"DEV_ID виходить за межі 4 біт (0..15): {dev_id}")

    irq_bit = 1 if irq_en else 0

    register_val = (
        (irq_bit << IRQ_EN_SHIFT)
        | (sys_clk << SYS_CLK_SHIFT)
        | (adc_val << ADC_VAL_SHIFT)
        | (dev_id << DEV_ID_SHIFT)
    )
    return register_val


def unpack_telemetry_register(register_val: int) -> dict:
    """
    Розпаковує 16-бітне число у словник значень окремих бітових полів
    за допомогою бітових зсувів праворуч (>>) та бітових масок (&).
    """
    irq_en = bool((register_val >> IRQ_EN_SHIFT) & IRQ_EN_MASK)
    sys_clk = (register_val >> SYS_CLK_SHIFT) & SYS_CLK_MASK
    adc_val = (register_val >> ADC_VAL_SHIFT) & ADC_VAL_MASK
    dev_id = (register_val >> DEV_ID_SHIFT) & DEV_ID_MASK

    return {
        "irq_en": irq_en,
        "sys_clk": sys_clk,
        "adc_val": adc_val,
        "dev_id": dev_id,
    }


def set_irq_flag(register_val: int) -> int:
    """Встановлює прапорець IRQ_EN (біт 15) у 1 за допомогою оператора |."""
    mask = 1 << IRQ_EN_SHIFT
    return register_val | mask


def clear_irq_flag(register_val: int) -> int:
    """Скидає прапорець IRQ_EN (біт 15) у 0 за допомогою операторів & та ~."""
    mask = ~(1 << IRQ_EN_SHIFT)
    return (register_val & mask) & 0xFFFF


def toggle_irq_flag(register_val: int) -> int:
    """Інвертує стан прапорця IRQ_EN (біт 15) за допомогою оператора ^."""
    mask = 1 << IRQ_EN_SHIFT
    return register_val ^ mask


def main() -> None:
    """Головна точка входу для демонстрації бітових операцій над апаратним регістром."""
    print("=" * 80)
    print(f"{'E(Register): ПОБІТОВЕ УПАКУВАННЯ ТА МАНІПУЛЯЦІЯ РЕГІСТРАМИ (ВАРІАНТ 1)':^80}")
    print("=" * 80)

    # Початкові інженерні параметри датчика
    initial_irq = False
    initial_clk = 21       # в межах 0..31
    initial_adc = 42       # в межах 0..63
    initial_channel = 7    # в межах 0..15

    # 1. Упакування регістра
    reg_word = pack_telemetry_register(initial_irq, initial_clk, initial_adc, initial_channel)

    print(f"Початкові поля: IRQ={initial_irq}, CLK={initial_clk}, ADC={initial_adc}, DEV_ID={initial_channel}")
    print(f"Упакований 16-бітний регістр:")
    print(f"  Десятковий формат (DEC): {reg_word:d}")
    print(f"  Шістнадцятковий (HEX):   0x{reg_word:04X}")
    print(f"  Двійковий формат (BIN):  0b{reg_word:016b}")
    print(f"  Вісімковий формат (OCT): 0o{reg_word:06o}")
    print("-" * 80)

    # 2. Розпакування та верифікація полів
    unpacked = unpack_telemetry_register(reg_word)
    print(f"{'РЕЗУЛЬТАТ РОЗПАКУВАННЯ ТА ВЕРИФІКАЦІЇ':^80}")
    print("-" * 80)
    print(f"IRQ_EN    : {unpacked['irq_en']} (очікувалося {initial_irq})")
    print(f"SYS_CLK   : {unpacked['sys_clk']} (очікувалося {initial_clk})")
    print(f"ADC_VAL   : {unpacked['adc_val']} (очікувалося {initial_adc})")
    print(f"DEV_ID    : {unpacked['dev_id']} (очікувалося {initial_channel})")
    print("-" * 80)

    # 3. Маніпуляція окремими бітовими прапорцями
    print(f"{'МАНІПУЛЯЦІЯ БІТОМ 15 (IRQ_EN)':^80}")
    print("-" * 80)
    reg_irq_set = set_irq_flag(reg_word)
    print(f"Після SET_IRQ:   0b{reg_irq_set:016b} (HEX: 0x{reg_irq_set:04X}, IRQ={unpack_telemetry_register(reg_irq_set)['irq_en']})")

    reg_irq_cleared = clear_irq_flag(reg_irq_set)
    print(f"Після CLEAR_IRQ: 0b{reg_irq_cleared:016b} (HEX: 0x{reg_irq_cleared:04X}, IRQ={unpack_telemetry_register(reg_irq_cleared)['irq_en']})")

    reg_irq_toggled = toggle_irq_flag(reg_irq_cleared)
    print(f"Після TOGGLE_IRQ:0b{reg_irq_toggled:016b} (HEX: 0x{reg_irq_toggled:04X}, IRQ={unpack_telemetry_register(reg_irq_toggled)['irq_en']})")
    print("=" * 80)

if __name__ == "__main__":
    main()