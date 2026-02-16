import requests
from rich import print
from rich.panel import Panel
from rich.table import Table
from rich.console import Console

console = Console()

print("[bold green]🌤 Welcome to my weather app[/bold green]")

city = input("Input your city: ").strip()

if not city:
    print("[bold red]City cannot be empty![/bold red]")
    raise SystemExit

url = f"https://wttr.in/{city}?format=1"

headers = {
    "User-Agent": "WeatherApp/1.0"
}

try:
    response = requests.get(url, headers=headers, timeout=10)
    response.raise_for_status()
    data = response.json()

    if "current_condition" not in data:
        print("[bold red]City not found! Please try again.[/bold red]")
        raise SystemExit

    current = data["current_condition"][0]

    condition = current.get("weatherDesc", [{}])[0].get("value", "N/A")
    temp_C = current.get("temp_C", "N/A")
    humidity = current.get("humidity", "N/A")
    wind_speed = current.get("windspeedKmph", "N/A")
    pressure = current.get("pressure", "N/A")
    uv_index = current.get("uvIndex", "N/A")
    visibility = current.get("visibility", "N/A")

    # Temperature color logic (safe)
    try:
        temp_value = int(temp_C)
        if temp_value >= 30:
            temp_style = "bold red"
        elif temp_value >= 20:
            temp_style = "bold yellow"
        else:
            temp_style = "bold cyan"
    except ValueError:
        temp_style = "white"

    table = Table(
        title=f"🌍 Weather in {city.title()}",
        show_lines=True,
        header_style="bold white"
    )

    table.add_column("Parameter", style="bold green")
    table.add_column("Value", justify="center")

    table.add_row("Condition", condition)
    table.add_row("Temperature (°C)", f"[{temp_style}]{temp_C}°C[/]")
    table.add_row("Humidity (%)", f"[blue]{humidity}%[/]")
    table.add_row("Wind Speed", f"[magenta]{wind_speed} km/h[/]")
    table.add_row("Pressure", f"{pressure} mb")
    table.add_row("UV Index", f"[yellow]{uv_index}[/]")
    table.add_row("Visibility", f"{visibility} km")

    console.print(Panel(table, border_style="bright_blue"))

except requests.exceptions.Timeout:
    print("[bold red]Request timed out. Try again later.[/bold red]")

except requests.exceptions.RequestException as e:
    print(f"[bold red]Network error:[/bold red] {e}")

except Exception as e:
    print(f"[bold red]Unexpected error:[/bold red] {e}")
