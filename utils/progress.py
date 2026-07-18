from rich.progress import Progress, BarColumn, TextColumn, TimeRemainingColumn, DownloadColumn, TransferSpeedColumn

class YtdlpRichProgress:
    def __init__(self):
        self.progress = Progress(
            TextColumn("[white]Progress[/white]"),
            BarColumn(bar_width=40, complete_style="white", finished_style="green"),
            TextColumn("[white]{task.percentage:>3.0f}%[/white]"),
            TextColumn(" "),
            DownloadColumn(),
            TextColumn(" "),
            TransferSpeedColumn(),
            TextColumn(" "),
            TextColumn("[white]ETA[/white]"),
            TimeRemainingColumn(),
        )
        self.task_id = None
        self.started = False

    def hook(self, d):
        if d['status'] == 'downloading':
            total = d.get('total_bytes') or d.get('total_bytes_estimate', 0)
            downloaded = d.get('downloaded_bytes', 0)
            
            if not self.started:
                self.progress.start()
                self.task_id = self.progress.add_task("download", total=float(total) if total else None)
                self.started = True
            
            if total and self.progress.tasks[self.task_id].total != total:
                self.progress.update(self.task_id, total=float(total))
                
            self.progress.update(self.task_id, completed=float(downloaded))
            
        elif d['status'] == 'finished':
            if self.started:
                total = self.progress.tasks[self.task_id].total or float(d.get('downloaded_bytes', 0))
                self.progress.update(self.task_id, completed=total)
                self.progress.stop()
                self.started = False
