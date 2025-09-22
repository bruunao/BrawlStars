import matplotlib.pyplot as plt
from matplotlib.widgets import Button
from matplotlib.ticker import MaxNLocator
import matplotlib.cm as cm
import matplotlib.colors as mcolors

# Change it before run the file
actualTrophies = 500

x_data = [0]
y_data = [actualTrophies]
last_annotation = None

fig, ax = plt.subplots()
plt.subplots_adjust(bottom=0.25)

ax.set_facecolor("#0C0C0C") 
fig.set_facecolor('black')

ax.set_title('Trophy Tracker', color='white')
ax.set_xlabel('Matches', color='white')
ax.set_ylabel('Total Trophies', color='white')

ax.tick_params(axis='x', colors='white')
ax.tick_params(axis='y', colors='white')

ax.spines['bottom'].set_color('white')
ax.spines['top'].set_color('white') 
ax.spines['right'].set_color('white')
ax.spines['left'].set_color('white')

line, = ax.plot(x_data, y_data, marker='o', linestyle='-')

ax.grid(True, color='gray', linestyle='--', linewidth=0.5) 
ax.xaxis.set_major_locator(MaxNLocator(integer=True))
ax.yaxis.set_major_locator(MaxNLocator(integer=True))

def update_plot(value_to_add):
    """Apenas adiciona novos dados e manda redesenhar."""
    x_data.append(x_data[-1] + 1)
    new_total = y_data[-1] + value_to_add
    y_data.append(new_total)
    redraw_plot()

def delete_last_point(event):
    """Apenas remove os últimos dados e manda redesenhar."""
    if len(x_data) > 1:
        x_data.pop()
        y_data.pop()
        redraw_plot()

def redraw_plot():
    """Função central que apaga a legenda antiga, desenha a nova e atualiza o gráfico."""
    global last_annotation
    
    if last_annotation:
        last_annotation.remove()

    line.set_data(x_data, y_data)
    
    ax.relim()
    ax.autoscale_view()
    
    last_point_x = x_data[-1]
    last_point_y = y_data[-1]

    last_annotation = ax.annotate(
        f'{last_point_y}',
        xy=(last_point_x, last_point_y),
        xytext=(0, 15),
        textcoords="offset points",
        ha='center', va='bottom',
        fontsize=9,
        color='white',
        bbox=dict(boxstyle="round,pad=0.3", fc="#007acc", ec="none", alpha=0.8)
    )

    plt.draw()

button_values = [-7, -6, -5, -4, -3, -2, -1, 0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15]
buttons = []
min_val, max_val = min(button_values), max(button_values)
norm = mcolors.TwoSlopeNorm(vmin=min_val, vcenter=0, vmax=max_val)
cmap = cm.get_cmap('RdYlGn')

total_buttons_width = 0.9
left_margin = (1 - total_buttons_width) / 2
button_width = (total_buttons_width / len(button_values)) * 0.9
button_spacing = (total_buttons_width / len(button_values)) * 0.1

for i, value in enumerate(button_values):
    button_color = cmap(norm(value))

    pos_x = left_margin + i * (button_width + button_spacing)
    axis_position = plt.axes([pos_x, 0.05, button_width, 0.075])
    
    button_text = f'{value:+.0f}'
    
    current_button = Button(axis_position, button_text, color=button_color, hovercolor='0.85')
    
    current_button.on_clicked(lambda event, val=value: update_plot(val))
    
    buttons.append(current_button)

delete_button_width = 0.05
delete_pos_x = 1 - (left_margin + button_spacing + delete_button_width)
delete_axis_position = plt.axes([delete_pos_x, 0.15, delete_button_width, 0.05])
delete_button = Button(delete_axis_position, 'Delete', color='#d11a2a', hovercolor='#e6404f')
delete_button.label.set_color('white')
delete_button.on_clicked(delete_last_point)
buttons.append(delete_button)

redraw_plot()

plt.show()