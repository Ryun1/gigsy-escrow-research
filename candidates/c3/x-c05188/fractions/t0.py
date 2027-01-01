from price import *; import pay, time
C=scored("swap"); print(price(pay.build("swap",pay.SWAP),C), price(pay.build("swap",pay.OLD),C)); C=scored("shop"); print(price(pay.build("shop",pay.SHOP),C)); t=time.time(); [price(pay.build("shop",pay.SHOP),C) for _ in range(100)]; print((time.time()-t)/100)
