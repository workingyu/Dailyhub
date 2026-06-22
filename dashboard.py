import os
import time

from datetime import datetime
from rich.text import Text
from rich.console import Console
from rich.panel import Panel
from rich.table import Table
from rich.rule import Rule

from weather import get_weather
from news import get_tech_news
from news import get_world_news
from exchange import get_rates
from monitor import *

now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

console = Console()

os.system("clear")

console.rule(now)

console.print()

#状态
cpu, cpu_color, cpu_icon = get_cpu_status(cpu)
ram, ram_color, ram_icon = get_ram_status(ram)
disk, disk_color, disk_icon = get_disk_status(disk)
download, upload = net_speed()

t = Text()
t.append(
    f"CPU  中央处理器 : {cpu}%     {cpu_icon}\n\n",
    style=cpu_color
)
t.append(
    f"RAM    内 存    : {ram}%    {ram_icon}\n\n",
    style=ram_color
)
t.append(
    f"DISK   磁 盘    : {disk}%   {disk_icon}\n\n",
    style=disk_color
)

t.append("NET     网 络    :\n\n", style="green")

t.append(
    f"\t下载速度: {download:.2f} MB/s\n\n",
    style="green"
)

t.append(
    f"\t上传速度: {upload:.2f} MB/s",
    style="green"
)

console.print(Panel(t, title="[cyan1]情况"))

#time.sleep(1)

# 天气
weather = get_weather()
t = Text()
t.append("Tokio\n\n",style="gold3")
t.append(weather["desc"]+"\n\n", style="bold green")
t.append(f"{weather['temp']}℃", style="cyan")

console.print(Panel(t, title="[bold green]天气"))


#time.sleep(1)


# 汇率
rates = get_rates()

table = Table(title="汇率")

table.add_column("货币对")
table.add_column("价格")

table.add_row(
    "USD/JPY",
    f"{rates['USDJPY']:.6f}"
)

table.add_row(
    "USD/CNY",
    f"{rates['USDCNY']:.6f}"
)

table.add_row(
    "JPY/CNY",
    f"{rates['JPYCNY']:.6f}"
)

console.print(table)

console.print()

#time.sleep(2)

#新闻
console.print(
    Rule("[bold blue]科技新闻")
)

for item in get_tech_news():

    console.print(
        f"[{item['id']}] {item['title']}"
    )

    console.print(
        f"{item['zh']}"
    )
    console.print(
        f"{item['link']}"
    )

    console.print()


#time.sleep(15)


console.print(
    Rule("[bold red]国际新闻")
)

for item in get_world_news():

    console.print(
        f"[{item['id']}] {item['title']}"
    )

    console.print(
        f"{item['zh']}"
    )

    console.print(
        f"{item['link']}"
    )

    console.print()



