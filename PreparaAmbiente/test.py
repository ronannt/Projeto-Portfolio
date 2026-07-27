from datetime import datetime, timedelta
from dateutil.relativedelta import relativedelta


data_vencimento = datetime(2026, 1, 20)
data_inicial = data_vencimento.date()
data = str(data_inicial)
print(type(data))