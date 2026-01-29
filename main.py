import resend
from rich.console import Console
from rich.panel import Panel
from rich.prompt import Prompt
from rich.text import Text

console = Console()

# API Key
resend.api_key = "Your Resend API Key"

# 标题
console.print(Panel.fit(
    "[bold cyan]📧 Resend MAIL SENDING CLIENT[/bold cyan]\n[dim]美化版终端界面[/dim]",
    border_style="cyan"
))

# 输入区域
receiver = Prompt.ask("📮 [bold green]reciver email:[/bold green]")
subject = Prompt.ask("📝 [bold yellow]Subject[/bold yellow]")

console.print(
    Panel(
        "Context of the email: [bold]HTML [/bold]\nSuch as:\n"
        "<h1>Hello</h1><p>This is an email for testing</p>",
        title="⚠ Tips",
        border_style="yellow"
    )
)

mailhtml = Prompt.ask("💌 [bold magenta]cnontext:[/bold magenta]")

# 预览
preview = f"""
[bold]Receiver:[/bold] {receiver}
[bold]Subject:[/bold] {subject}
[bold]Context:[/bold]
{mailhtml}
"""

console.print(Panel(preview, title="📋 Email Preview", border_style="green"))

# 确认发送
confirm = Prompt.ask(
    "Send the email?(y/n)",
    choices=["y", "n"],
    default="y"
)

if confirm == "n":
    console.print("[bold red]❌ Deleted[/bold red]")
    exit()

# 发送
params: resend.Emails.SendParams = {
    "from": "Your name <username@your-domain.xxx>",
    "to": [receiver],
    "subject": subject,
    "html": mailhtml
}

console.print("[bold cyan]🚀 Sending the email...[/bold cyan]")

try:
    email = resend.Emails.send(params)
    console.print(
        Panel(
            Text(str(email), style="bold green"),
            title="✅ Success!",
            border_style="green"
        )
    )
except Exception as e:
    console.print(
        Panel(
            Text(str(e), style="bold red"),
            title="❌ There's some problem...",
            border_style="red"
        )
    )
