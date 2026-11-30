"""Оценочный расчёт мощности и тепловыделения серверного оборудования
(вариант 13: инфраструктура БД для оптовой торговли)."""
import math

PSU_EFF = 0.94        # КПД блока питания (класс 80 PLUS Platinum при нагрузке 50-100 %)
CPU_UTIL = 0.85       # доля TDP процессора при пиковой рабочей нагрузке
PF = 0.95             # коэффициент мощности ИБП/БП
UPS_RESERVE = 1.25    # запас по мощности ИБП
PUE = 1.5             # эффективность ЦОД/серверной (учебная оценка)
TARIFF = 8.0          # руб./кВт·ч (допущение)
RHO, CP, DT = 1.2, 1005.0, 12.0   # плотность воздуха, теплоёмкость, нагрев воздуха, К
W_TO_BTU = 3.412

# (название, [(компонент, кол-во, Вт на единицу, учитывать_CPU_UTIL)])
SERVERS = [
    ("БД-основной (DB1)", [("CPU 125 Вт TDP", 2, 125, True), ("RAM DDR4 32 ГБ", 8, 5, False),
                           ("NVMe SSD", 4, 9, False), ("NIC/HBA", 1, 20, False), ("Плата+вентиляторы", 1, 60, False)]),
    ("БД-реплика (DB2)",  [("CPU 125 Вт TDP", 2, 125, True), ("RAM DDR4 32 ГБ", 8, 5, False),
                           ("NVMe SSD", 4, 9, False), ("NIC/HBA", 1, 20, False), ("Плата+вентиляторы", 1, 60, False)]),
    ("Приложение (APP)",  [("CPU 105 Вт TDP", 1, 105, True), ("RAM DDR4 16 ГБ", 4, 5, False),
                           ("SSD SATA", 2, 9, False), ("NIC", 1, 10, False), ("Плата+вентиляторы", 1, 40, False)]),
    ("Мониторинг/резерв (MON)", [("CPU 85 Вт TDP", 1, 85, True), ("RAM DDR4 16 ГБ", 4, 5, False),
                           ("HDD 3,5\"", 4, 8, False), ("NIC", 1, 10, False), ("Плата+вентиляторы", 1, 40, False)]),
]
NETWORK = [("Коммутатор L3 48 портов", 120), ("Межсетевой экран", 60)]


def server_dc_power(parts):
    return sum(n * w * (CPU_UTIL if cpu else 1.0) for _, n, w, cpu in parts)


def main():
    total_ac = 0.0
    print(f"{'Узел':<26}{'P_DC,Вт':>9}{'P_AC,Вт':>9}")
    for name, parts in SERVERS:
        dc = server_dc_power(parts)
        ac = dc / PSU_EFF
        total_ac += ac
        print(f"{name:<26}{dc:>9.1f}{ac:>9.1f}")
    net = sum(w for _, w in NETWORK)
    total_ac += net
    print(f"{'Сетевое оборудование':<26}{net:>9.1f}{net:>9.1f}")
    q_btu = total_ac * W_TO_BTU
    s_va = total_ac / PF
    ups_va = s_va * UPS_RESERVE
    airflow = total_ac / (RHO * CP * DT)            # м3/с
    cfm = airflow * 2118.88
    e_year = total_ac * 8760 / 1000                 # кВт·ч/год (IT)
    e_total = e_year * PUE
    print(f"Суммарная потребляемая мощность P = {total_ac:.0f} Вт = {total_ac/1000:.2f} кВт")
    print(f"Тепловыделение Q = P = {total_ac:.0f} Вт = {q_btu:.0f} БТЕ/ч")
    print(f"Полная мощность S = P/PF = {s_va:.0f} ВА; ИБП с запасом 25 % >= {ups_va:.0f} ВА")
    print(f"Расход воздуха V = Q/(rho*c*dT) = {airflow:.3f} м3/с = {cfm:.0f} CFM")
    print(f"Энергия IT за год = {e_year:.0f} кВт*ч; с учётом PUE={PUE}: {e_total:.0f} кВт*ч")
    print(f"Стоимость электроэнергии за год при {TARIFF} руб./кВт*ч: {e_total*TARIFF:,.0f} руб.".replace(",", " "))
    print(f"Холодопроизводительность >= {total_ac*1.2/1000:.2f} кВт (запас 20 %)")


if __name__ == "__main__":
    main()
