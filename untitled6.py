import numpy as np
import matplotlib.pyplot as plt

n_nodes = 6
nodes = np.linspace(0, 1, n_nodes)
x = np.linspace(-0.1, 1.1, 400)

for i in range(1, n_nodes-1):
    y = np.piecewise(x, 
                     [x < nodes[i-1], 
                      (x >= nodes[i-1]) & (x <= nodes[i]), 
                      (x > nodes[i]) & (x <= nodes[i+1]), 
                      x > nodes[i+1]],
                     [0, 
                      lambda x: (x-nodes[i-1])/(nodes[i]-nodes[i-1]), 
                      lambda x: (nodes[i+1]-x)/(nodes[i+1]-nodes[i]), 
                      0])
    plt.plot(x, y, lw=2, label=f"$\phi_{{{i}}}(x)$")

plt.xticks(nodes, [f'$x_{{{i}}}$' for i in range(n_nodes)])
plt.yticks([0, 1])
plt.xlabel('$x$')

plt.legend(ncol=2, fontsize=10)
plt.title('Piecewise Linear Basis Functions')
plt.grid(True, linestyle=':')
plt.tight_layout()
plt.savefig("piecewise.pdf")
plt.show()