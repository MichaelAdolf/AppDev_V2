"""Pure, EUR-denominated hypothetical long-equity trade planning."""
from dataclasses import dataclass
from math import floor,isfinite

@dataclass(frozen=True)
class TradePlanResult:
    quantity:int
    entry_price:float
    stop_price:float
    target_price:float
    risk_budget:float
    risk_per_share:float
    invested_total:float
    capital_used_pct:float
    gross_loss_at_stop:float
    net_loss_at_stop:float
    gross_profit_at_target:float
    net_profit_at_target:float
    reward_risk_ratio:float
    notes:tuple[str,...]

class TradePlanningUseCase:
    @staticmethod
    def calculate(capital,risk_pct,entry_price,stop_price,target_price,buy_fee=0.0,sell_fee=0.0):
        vals=(capital,risk_pct,entry_price,stop_price,target_price,buy_fee,sell_fee)
        if any(not isinstance(v,(int,float)) or not isfinite(v) for v in vals):
            raise ValueError('Alle Eingaben müssen endliche Zahlen sein.')
        if capital<=0 or entry_price<=0 or risk_pct<=0 or risk_pct>100:
            raise ValueError('Kapital und Einstieg müssen positiv sein; Risikoquote muss zwischen 0 und 100 % liegen.')
        if not 0<stop_price<entry_price<target_price:
            raise ValueError('Für einen Long-Trade muss 0 < Stop < Einstieg < Ziel gelten.')
        if buy_fee<0 or sell_fee<0:raise ValueError('Gebühren dürfen nicht negativ sein.')
        if buy_fee>=capital:raise ValueError('Kaufgebühr übersteigt das verfügbare Kapital.')
        budget=capital*risk_pct/100
        risk_per_share=entry_price-stop_price
        # Risk budget includes both fees; assumes execution at stop, no slippage.
        risk_quantity=max(0,floor((budget-buy_fee-sell_fee)/risk_per_share))
        cash_quantity=max(0,floor((capital-buy_fee)/entry_price))
        qty=min(risk_quantity,cash_quantity)
        invested=qty*entry_price+buy_fee if qty else 0.0
        loss=qty*risk_per_share
        gain=qty*(target_price-entry_price)
        net_loss=loss+buy_fee+sell_fee if qty else 0.0
        net_gain=gain-buy_fee-sell_fee if qty else 0.0
        return TradePlanResult(qty,entry_price,stop_price,target_price,budget,risk_per_share,invested,
            invested/capital*100 if qty else 0.0,loss,net_loss,gain,net_gain,
            net_gain/net_loss if qty and net_loss>0 else 0.0,
            ('Rechnerische Planung, keine Order oder Kaufempfehlung.',
             'Stop-Ausführung ist nicht garantiert: Kurslücken, Slippage, Steuern und Wechselkursbewegungen können Ergebnisse verändern.',
             'Nur ganze Aktien; Gebühren als feste EUR-Gesamtbeträge.'))
