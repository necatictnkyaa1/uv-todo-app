"""Ana uygulama dosyası"""

import sys
from rich.console import Console
from rich.table import Table
from rich.prompt import Prompt, Confirm
from rich.panel import Panel
from rich.text import Text

from todo import TodoManager, TodoStatus
from storage import TodoStorage


class TodoApp:
    def __init__(self):
        self.console = Console()
        self.todo_manager = TodoManager()
        self.storage = TodoStorage()

        # Başlangıçta todo'ları yükle
        self.storage.load_todos(self.todo_manager)

    def show_menu(self):
        """Ana menüyü göster"""
        menu_text = """
[bold blue]Todo List Uygulaması[/bold blue]

1. Todo'ları listele
2. Yeni todo ekle
3. Todo'yu tamamla
4. Todo'yu geri al
5. Todo'yu düzenle
6. Todo'yu sil
7. İstatistikler
8. Çıkış
"""
        panel = Panel(menu_text, title="Ana Menü", border_style="green")
        self.console.print(panel)

    def list_todos(self, filter_type: str = "all"):
        """Todo'ları listele"""
        if filter_type == "pending":
            todos = self.todo_manager.get_pending_todos()
            title = "Bekleyen Todo'lar"
        elif filter_type == "completed":
            todos = self.todo_manager.get_completed_todos()
            title = "Tamamlanan Todo'lar"
        else:
            todos = self.todo_manager.get_all_todos()
            title = "Tüm Todo'lar"

        if not todos:
            self.console.print(f"[yellow]{title} listesi boş![/yellow]")
            return

        table = Table(title=title)
        table.add_column("ID", justify="center", style="cyan")
        table.add_column("Başlık", style="magenta")
        table.add_column("Açıklama", style="white")
        table.add_column("Durum", justify="center")
        table.add_column("Oluşturulma", justify="center", style="dim")

        for todo in todos:
            status_text = "✅" if todo.status == TodoStatus.COMPLETED else "⏳"
            status_color = "green" if todo.status == TodoStatus.COMPLETED else "yellow"

            table.add_row(
                str(todo.id),
                todo.title,
                (
                    todo.description[:50] + "..."
                    if len(todo.description) > 50
                    else todo.description
                ),
                f"[{status_color}]{status_text}[/{status_color}]",
                todo.created_at.strftime("%d.%m.%Y %H:%M"),
            )

        self.console.print(table)

    def add_todo(self):
        """Yeni todo ekle"""
        self.console.print("\n[bold green]Yeni Todo Ekle[/bold green]")

        title = Prompt.ask("Todo başlığı")
        description = Prompt.ask("Açıklama (opsiyonel)", default="")

        todo = self.todo_manager.add_todo(title, description)
        self.storage.save_todos(self.todo_manager)

        self.console.print(f"[green]✅ Todo başarıyla eklendi! (ID: {todo.id})[/green]")

    def complete_todo(self):
        """Todo'yu tamamla"""
        pending_todos = self.todo_manager.get_pending_todos()

        if not pending_todos:
            self.console.print("[yellow]Tamamlanacak todo bulunamadı![/yellow]")
            return

        self.list_todos("pending")

        try:
            todo_id = int(Prompt.ask("\nTamamlanacak todo ID'si"))

            if self.todo_manager.complete_todo(todo_id):
                self.storage.save_todos(self.todo_manager)
                self.console.print(f"[green]✅ Todo {todo_id} tamamlandı![/green]")
            else:
                self.console.print(f"[red]❌ ID {todo_id} ile todo bulunamadı![/red]")

        except ValueError:
            self.console.print("[red]❌ Geçersiz ID![/red]")

    def uncomplete_todo(self):
        """Todo'yu geri al"""
        completed_todos = self.todo_manager.get_completed_todos()

        if not completed_todos:
            self.console.print("[yellow]Geri alınacak todo bulunamadı![/yellow]")
            return

        self.list_todos("completed")

        try:
            todo_id = int(Prompt.ask("\nGeri alınacak todo ID'si"))

            if self.todo_manager.uncomplete_todo(todo_id):
                self.storage.save_todos(self.todo_manager)
                self.console.print(f"[green]✅ Todo {todo_id} geri alındı![/green]")
            else:
                self.console.print(f"[red]❌ ID {todo_id} ile todo bulunamadı![/red]")

        except ValueError:
            self.console.print("[red]❌ Geçersiz ID![/red]")

    def edit_todo(self):
        """Todo'yu düzenle"""
        all_todos = self.todo_manager.get_all_todos()

        if not all_todos:
            self.console.print("[yellow]Düzenlenecek todo bulunamadı![/yellow]")
            return

        self.list_todos()

        try:
            todo_id = int(Prompt.ask("\nDüzenlenecek todo ID'si"))
            todo = self.todo_manager.get_todo(todo_id)

            if not todo:
                self.console.print(f"[red]❌ ID {todo_id} ile todo bulunamadı![/red]")
                return

            self.console.print(f"\nMevcut başlık: [cyan]{todo.title}[/cyan]")
            new_title = Prompt.ask(
                "Yeni başlık (boş bırakın değişiklik yapmazsınız)", default=""
            )

            self.console.print(f"Mevcut açıklama: [cyan]{todo.description}[/cyan]")
            new_description = Prompt.ask(
                "Yeni açıklama (boş bırakın değişiklik yapmazsınız)", default=""
            )

            updated = False
            if new_title:
                todo.title = new_title
                updated = True
            if new_description:
                todo.description = new_description
                updated = True

            if updated:
                self.storage.save_todos(self.todo_manager)
                self.console.print(f"[green]✅ Todo {todo_id} güncellendi![/green]")
            else:
                self.console.print("[yellow]Hiçbir değişiklik yapılmadı.[/yellow]")

        except ValueError:
            self.console.print("[red]❌ Geçersiz ID![/red]")

    def delete_todo(self):
        """Todo'yu sil"""
        all_todos = self.todo_manager.get_all_todos()

        if not all_todos:
            self.console.print("[yellow]Silinecek todo bulunamadı![/yellow]")
            return

        self.list_todos()

        try:
            todo_id = int(Prompt.ask("\nSilinecek todo ID'si"))
            todo = self.todo_manager.get_todo(todo_id)

            if not todo:
                self.console.print(f"[red]❌ ID {todo_id} ile todo bulunamadı![/red]")
                return

            if Confirm.ask(
                f"'{todo.title}' todo'sunu silmek istediğinizden emin misiniz?"
            ):
                self.todo_manager.delete_todo(todo_id)
                self.storage.save_todos(self.todo_manager)
                self.console.print(f"[green]✅ Todo {todo_id} silindi![/green]")
            else:
                self.console.print("[yellow]Silme işlemi iptal edildi.[/yellow]")

        except ValueError:
            self.console.print("[red]❌ Geçersiz ID![/red]")

    def show_stats(self):
        """İstatistikleri göster"""
        all_todos = self.todo_manager.get_all_todos()
        pending_todos = self.todo_manager.get_pending_todos()
        completed_todos = self.todo_manager.get_completed_todos()

        stats_text = f"""
[bold]Toplam Todo:[/bold] {len(all_todos)}
[bold yellow]Bekleyen:[/bold yellow] {len(pending_todos)}
[bold green]Tamamlanan:[/bold green] {len(completed_todos)}

[bold]Tamamlanma Oranı:[/bold] {(len(completed_todos) / len(all_todos) * 100) if all_todos else 0:.1f}%
"""

        panel = Panel(stats_text, title="📊 İstatistikler", border_style="blue")
        self.console.print(panel)

    def run(self):
        """Ana uygulama döngüsü"""
        self.console.print(
            "[bold green]Todo List Uygulamasına Hoş Geldiniz! 🎉[/bold green]\n"
        )

        while True:
            try:
                self.show_menu()

                choice = Prompt.ask(
                    "Seçiminiz", choices=["1", "2", "3", "4", "5", "6", "7", "8"]
                )

                if choice == "1":
                    filter_choice = Prompt.ask(
                        "Hangi todo'ları görüntülemek istiyorsunuz?",
                        choices=["all", "pending", "completed"],
                        default="all",
                    )
                    self.list_todos(filter_choice)

                elif choice == "2":
                    self.add_todo()

                elif choice == "3":
                    self.complete_todo()

                elif choice == "4":
                    self.uncomplete_todo()

                elif choice == "5":
                    self.edit_todo()

                elif choice == "6":
                    self.delete_todo()

                elif choice == "7":
                    self.show_stats()

                elif choice == "8":
                    self.console.print("[bold blue]Güle güle! 👋[/bold blue]")
                    break

                # Devam etmek için Enter tuşuna basılmasını bekle
                if choice != "8":
                    Prompt.ask(
                        "\n[dim]Devam etmek için Enter tuşuna basın...[/dim]",
                        default="",
                    )
                    self.console.clear()

            except KeyboardInterrupt:
                self.console.print(
                    "\n[bold blue]Uygulama kapatılıyor... 👋[/bold blue]"
                )
                break
            except Exception as e:
                self.console.print(f"[red]Hata: {e}[/red]")


def main():
    """Ana fonksiyon"""
    app = TodoApp()
    app.run()


if __name__ == "__main__":
    main()
