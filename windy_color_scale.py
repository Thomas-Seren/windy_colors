from matplotlib import pyplot as plt
from matplotlib import colors
import numpy as np

wind_points = np.array([
    [0, 0.15],
    [10, 0.37],
    [20, 0.55],
    [30, 0.7],
    [40, 0.75],
    [80, 0.85],
    [400, 1.0],
])

wind_colors = {
    0: 'blue',
    1: 'cyan',
    # 5: 'turquoise',
    10: 'limegreen',
    15: 'greenyellow',
    20: 'yellow',
    25: 'orange',
    30: 'salmon',
    40: 'firebrick',
    60: 'magenta',
    80: 'darkmagenta',
    100: 'indigo',
    # 150: 'black',
    400: 'white',
}
def c_val(data, points):
    c = np.ones_like(data) * points[0,1]
    for ii in range(len(points)):
        sel = data>=points[ii,0]
        if ii == len(points) - 1:
            c[sel] = points[ii,1]
            continue
        c[sel] = points[ii, 1] + (data[sel]  - points[ii,0]) / (points[ii+1,0] - points[ii, 0]) * (points[ii+1,1] - points[ii, 1])

    return c

class ColorMap(object):
    def __init__(self, color_dict, factor=1.0, alpha=.9):
        self.color_dict = color_dict
        self.factor = factor
        self.alpha = alpha

    def rgba(self, color_name):
        rgb = np.array(colors.to_rgba(color_name))
        rgb[:3] = rgb[:3] * self.alpha + (1-self.alpha) * np.ones(3)
        return np.round(rgb * 255)

    def windy_table(self):
        lines = []
        for value, color in self.color_dict.items():
            lines.append(f'[{np.round(value*self.factor,2)},[{','.join([str(p) for p in self.rgba(color)])}]]')

        print(f'[{',\n'.join(lines)}]')

if __name__ == '__main__':
    cm = ColorMap(wind_colors, 1./3.6)
    cm.windy_table()

    a=b
    color_map = 'gist_ncar'
    cmap = plt.get_cmap('gist_ncar')
    rgba = np.round(np.array(cmap(0.5)) * 255).astype(int)
    # windspeeds = np.linspace(0,50, 1001)
    n = 1001
    x = np.linspace(0,100, n)

    y = (0, 100)
    X, Y = np.meshgrid(x,y)
    X_lin = (X - X.min())/(X.max() - X.min())

    Z = c_val(X, wind_points)

    v_max = 50
    # Z = (Z-Z.min()) / (Z.max() - Z.min()) * v_max

    # Z = Z+10
    fig, ax = plt.subplots(nrows=2)
    ax[0].pcolormesh(X_lin, Y, X_lin, cmap=cmap)
    ax[0].plot(wind_points[:,1], wind_points[:,0],'x-')
    ax[0].set_ylim(y)
    ax[1].pcolormesh(X, Y, Z, cmap=cmap,vmin=0, vmax=1)

    ax[1].get_yaxis().set_visible(False)
    plt.tight_layout()
    plt.show()
    wind_speed_ms = np.concatenate((np.arange(0,20,.5), np.arange(20,101,10)))
    scale_points = cmap(c_val(3.6*wind_speed_ms, wind_points))
    lines = []
    for speed, scale_point in zip(wind_speed_ms, scale_points):
        lines.append(f'[{speed},[{','.join([str(round(p*255)) for p in scale_point])}]]')
    print(f'[{',\n'.join(lines)}]')