#!/usr/bin/env python3
import matplotlib.pyplot as plt
import numpy as np
fobj=plt.figure(figsize=(10,6))
spobj=fobj.add_subplot(1,1,1)
stud_name_xticks='Ann Mary John Ravi Hari'.split()
x_val=np.arange(len(stud_name_xticks))
stud_height=[170,175,165,160,170]
spobj.stem(stud_height)
spobj.set_xticks(x_val)
spobj.set_xticklabels(stud_name_xticks)
plt.show()
