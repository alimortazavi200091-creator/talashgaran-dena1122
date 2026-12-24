class RiskManager:
    MAX_RISK = 0.01
    MAX_DAILY_LOSS = 0.03

    def __init__(self, balance):
        self.balance = balance
        self.daily_loss = 0.0

    def position_size(self, entry, sl):
        risk = self.balance * self.MAX_RISK
        return risk / abs(entry - sl)

    def can_trade(self):
        return self.daily_loss < self.balance * self.MAX_DAILY_LOSS

    def register_loss(self, loss):
        self.daily_loss += abs(loss)
