from pstats import Stats

import customtkinter as ctk
from System.system_monitor import SystemMonitor
from Personality.mood_manager import MoodManager

# -----------------------------
# XEDI: Appearance and Settings
# -----------------------------

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("dark-blue")

BackgroundColor = "#100B18"
PanelColor = "#24113F"
PurpleColor = "#8B5CF6"
LavenderColor = "#C4A3FF"
TextColor = "#F3EEFF"
MutedColor = "#B6A9C9"


# -----------------------------
# Main Window
# -----------------------------

App = ctk.CTk()
App.title("XEDI - Personal AI Assistant")
App.geometry("1000x650")
App.minsize(800, 550)
App.configure(fg_color=BackgroundColor)

App.grid_columnconfigure(1, weight=1)
App.grid_rowconfigure(0, weight=1)


# -----------------------------
# Sidebar
# -----------------------------

Sidebar = ctk.CTkFrame(
    App,
    width=220,
    corner_radius=0,
    fg_color=PanelColor
)
Sidebar.grid(row=0, column=0, sticky="nsew")
Sidebar.grid_propagate(False)

Logo = ctk.CTkLabel(
    Sidebar,
    text="XEDI",
    font=("Segoe UI", 32, "bold"),
    text_color=LavenderColor
)
Logo.pack(pady=(30, 0))

Subtitle = ctk.CTkLabel(
    Sidebar,
    text="PERSONAL AI ASSISTANT",
    font=("Segoe UI", 10),
    text_color=MutedColor
)
Subtitle.pack(pady=(2, 35))

MoodLabel = ctk.CTkLabel(
    Sidebar,
    text="● CALM",
    font=("Segoe UI", 14, "bold"),
    text_color=LavenderColor
)
MoodLabel.pack(pady=10)

MoodTestFrame = ctk.CTkFrame(
    Sidebar,
    fg_color="transparent"
)
MoodTestFrame.pack(pady=10)

MoodOptions = [
    ("Calm", "CALM"),
    ("Curious", "CURIOUS"),
    ("Focused", "FOCUSED"),
    ("Playful", "PLAYFUL")
]

for ButtonText, MoodName in MoodOptions:
    MoodButton = ctk.CTkButton(
        MoodTestFrame,
        text=ButtonText,
        width=150,
        height=30,
        fg_color="#39205C",
        hover_color="#59338A",
        command=lambda Name=MoodName: TestMood(Name)
    )
    MoodButton.pack(pady=4)


SidebarInfo = ctk.CTkLabel(
    Sidebar,
    text="System status: Online",
    font=("Segoe UI", 12),
    text_color=MutedColor
)
SidebarInfo.pack(pady=5)


# -----------------------------
# Main Content Area
# -----------------------------

MainArea = ctk.CTkFrame(
    App,
    fg_color="transparent"
)
MainArea.grid(
    row=0,
    column=1,
    sticky="nsew",
    padx=25,
    pady=25
)

MainArea.grid_columnconfigure(0, weight=1)

WelcomeLabel = ctk.CTkLabel(
    MainArea,
    text="Good day. I'm XEDI.",
    font=("Segoe UI", 26, "bold"),
    text_color=TextColor
)
WelcomeLabel.grid(
    row=0,
    column=0,
    sticky="w",
    pady=(5, 5)
)

DescriptionLabel = ctk.CTkLabel(
    MainArea,
    text="Your machine is under observation. No funny business.",
    font=("Segoe UI", 13),
    text_color=MutedColor
)
DescriptionLabel.grid(
    row=1,
    column=0,
    sticky="w",
    pady=(0, 25)
)


# -----------------------------
# System Monitoring Panel
# -----------------------------

MonitorPanel = ctk.CTkScrollableFrame(
    MainArea,
    fg_color=PanelColor,
    corner_radius=15
)
MonitorPanel.grid(
    row=2,
    column=0,
    sticky="ew",
    pady=(0, 20)
)

MonitorTitle = ctk.CTkLabel(
    MonitorPanel,
    text="SYSTEM MONITOR",
    font=("Segoe UI", 16, "bold"),
    text_color=LavenderColor
)
MonitorTitle.pack(
    anchor="w",
    padx=20,
    pady=(18, 15)
)


# CPU
CpuLabel = ctk.CTkLabel(
    MonitorPanel,
    text="CPU Usage: --%",
    text_color=TextColor
)
CpuLabel.pack(anchor="w", padx=20)

CpuBar = ctk.CTkProgressBar(
    MonitorPanel,
    progress_color=PurpleColor
)
CpuBar.pack(fill="x", padx=20, pady=(5, 15))
CpuBar.set(0)


# RAM
RamLabel = ctk.CTkLabel(
    MonitorPanel,
    text="RAM Usage: --%",
    text_color=TextColor
)
RamLabel.pack(anchor="w", padx=20)

RamBar = ctk.CTkProgressBar(
    MonitorPanel,
    progress_color=PurpleColor
)
RamBar.pack(fill="x", padx=20, pady=(5, 15))
RamBar.set(0)


# Disk
DiskLabel = ctk.CTkLabel(
    MonitorPanel,
    text="Disk Usage: --%",
    text_color=TextColor
)
DiskLabel.pack(anchor="w", padx=20)

DiskBar = ctk.CTkProgressBar(
    MonitorPanel,
    progress_color=PurpleColor
)
DiskBar.pack(fill="x", padx=20, pady=(5, 20))
DiskBar.set(0)



# GPU Usage
GPUUsageLabel = ctk.CTkLabel(
    MonitorPanel,
    text="GPU Usage: Loading...",
    text_color=TextColor
)
GPUUsageLabel.pack(anchor="w", padx=20, pady=(10, 3))

GPUUsageBar = ctk.CTkProgressBar(
    MonitorPanel,
    progress_color=PurpleColor,
    fg_color="#39205C"
)
GPUUsageBar.pack(fill="x", padx=20, pady=(5, 15))
GPUUsageBar.set(0)


# GPU Memory (VRAM)
GPUMemoryLabel = ctk.CTkLabel(
    MonitorPanel,
    text="GPU Memory: Loading...",
    text_color=TextColor
)
GPUMemoryLabel.pack(anchor="w", padx=20)

GPUMemoryBar = ctk.CTkProgressBar(
    MonitorPanel,
    progress_color=LavenderColor,
    fg_color="#39205C"
)
GPUMemoryBar.pack(fill="x", padx=20, pady=(5, 15))
GPUMemoryBar.set(0)


# GPU Temperature
GPUTempLabel = ctk.CTkLabel(
    MonitorPanel,
    text="GPU Temperature: Loading...",
    text_color=TextColor
)
GPUTempLabel.pack(anchor="w", padx=20)

GPUTempBar = ctk.CTkProgressBar(
    MonitorPanel,
    progress_color=LavenderColor,
    fg_color="#39205C"
)
GPUTempBar.pack(fill="x", padx=20, pady=(5, 20))
GPUTempBar.set(0)


# -----------------------------
# Network Monitoring
# -----------------------------

NetworkTitle = ctk.CTkLabel(
    MonitorPanel,
    text="NETWORK PERFORMANCE",
    font=("Segoe UI", 16, "bold"),
    text_color=LavenderColor
)
NetworkTitle.pack(
    anchor="w",
    padx=20,
    pady=(15, 10)
)

# Download Speed
DownloadLabel = ctk.CTkLabel(
    MonitorPanel,
    text="Download: 0.00 Mbps",
    text_color=TextColor
)
DownloadLabel.pack(anchor="w", padx=20)

DownloadBar = ctk.CTkProgressBar(
    MonitorPanel,
    progress_color=LavenderColor,
    fg_color="#39205C"
)
DownloadBar.pack(fill="x", padx=20, pady=(5, 15))
DownloadBar.set(0)

# Upload Speed
UploadLabel = ctk.CTkLabel(
    MonitorPanel,
    text="Upload: 0.00 Mbps",
    text_color=TextColor
)
UploadLabel.pack(anchor="w", padx=20)

UploadBar = ctk.CTkProgressBar(
    MonitorPanel,
    progress_color=PurpleColor,
    fg_color="#39205C"
)
UploadBar.pack(fill="x", padx=20, pady=(5, 10))
UploadBar.set(0)

# Total Network Data
NetworkTotalLabel = ctk.CTkLabel(
    MonitorPanel,
    text="Received: 0 MB | Sent: 0 MB",
    text_color=MutedColor,
    font=("Segoe UI", 11)
)
NetworkTotalLabel.pack(
    anchor="w",
    padx=20,
    pady=(0, 20)
)


# -----------------------------
# AI Assistant Placeholder
# -----------------------------

AssistantPanel = ctk.CTkFrame(
    MainArea,
    fg_color=PanelColor,
    corner_radius=15
)
AssistantPanel.grid(
    row=3,
    column=0,
    sticky="ew"
)

AssistantTitle = ctk.CTkLabel(
    AssistantPanel,
    text="XEDI INTELLIGENCE",
    font=("Segoe UI", 16, "bold"),
    text_color=LavenderColor
)
AssistantTitle.pack(
    anchor="w",
    padx=20,
    pady=(18, 5)
)

AssistantMessage = ctk.CTkLabel(
    AssistantPanel,
    text=(
        "AI connection pending.\n"
        "My brain is still being installed. "
        "Please resist the urge to unplug it."
    ),
    font=("Segoe UI", 13),
    text_color=TextColor,
    justify="left",
    wraplength=650
)
AssistantMessage.pack(
    anchor="w",
    padx=20,
    pady=(5, 20)
)


# -----------------------------
# System Monitoring
# -----------------------------

Monitor = SystemMonitor()
Mood = MoodManager()


def TestMood(NewMood):
    Mood.SetMood(NewMood)

    MoodLabel.configure(
        text=f"● {Mood.GetMood()}",
        text_color=Mood.GetColor()
    )




def UpdateSystemStats():
    Stats = Monitor.GetStats()

    CpuUsage = Stats["CPU"]
    RamUsage = Stats["RAM"]
    DiskUsage = Stats["Disk"]
    DownloadSpeed = Stats["Download_Speed"]
    UploadSpeed = Stats["Upload_Speed"]
    NetworkReceived = Stats["Network_Received"]
    NetworkSent = Stats["Network_Sent"]
    GPUTemperature = Stats["GPU_Temp"]
    GPUUsage = Stats["GPU_Usage"]
    GPUMemoryUsed = Stats["GPU_Memory_Used"]
    GPUMemoryTotal = Stats["GPU_Memory_Total"]

    # Update GPU Usage
    if GPUUsage is not None:
        GPUUsageLabel.configure(
            text=f"GPU Usage: {GPUUsage}%"
        )
        GPUUsageBar.set(min(GPUUsage / 100, 1))
    else:
        GPUUsageLabel.configure(
            text="GPU Usage: Unavailable"
        )
        GPUUsageBar.set(0)

    # Update GPU Memory
    if GPUMemoryUsed is not None and GPUMemoryTotal:
        GPUMemoryLabel.configure(
            text=f"GPU Memory: {GPUMemoryUsed / 1024:.2f} / "
                 f"{GPUMemoryTotal / 1024:.2f} GB"
        )
        GPUMemoryBar.set(
            min(GPUMemoryUsed / GPUMemoryTotal, 1)
        )
    else:
        GPUMemoryLabel.configure(
            text="GPU Memory: Unavailable"
        )
        GPUMemoryBar.set(0)

    # GPU Temperature
    if GPUTemperature is not None:
        GPUTempLabel.configure(
            text=f"GPU Temperature: {GPUTemperature}°C"
        )
        GPUTempBar.set(min(GPUTemperature / 100, 1))
    else:
        GPUTempLabel.configure(
            text="GPU Temperature: Unavailable"
        )
        GPUTempBar.set(0)

    # Update XEDI's artificial mood
    Mood.UpdateFromSystem(CpuUsage, RamUsage)

    MoodLabel.configure(
        text=f"● {Mood.GetMood()}",
        text_color=Mood.GetColor()
    )

    # Update system information
    CpuLabel.configure(
        text=f"CPU Usage: {CpuUsage:.1f}%"
    )
    RamLabel.configure(
        text=f"RAM Usage: {RamUsage:.1f}%"
    )
    DiskLabel.configure(
        text=f"Disk Usage (C:): {DiskUsage:.1f}%"
    )


    # Update Network Information
    DownloadLabel.configure(
        text=f"Download: {DownloadSpeed:.2f} Mbps"
    )

    UploadLabel.configure(
        text=f"Upload: {UploadSpeed:.2f} Mbps"
    )

    # Progress bars use a display scale of 100 Mbps
    DownloadBar.set(min(DownloadSpeed / 100, 1))
    UploadBar.set(min(UploadSpeed / 100, 1))

    # Convert cumulative bytes to MB for display
    NetworkTotalLabel.configure(
        text=(
            f"Received: {NetworkReceived / 1_000_000:.1f} MB"
            f" | Sent: {NetworkSent / 1_000_000:.1f} MB"
        )
    )

    # Update progress bars
    CpuBar.set(CpuUsage / 100)
    RamBar.set(RamUsage / 100)
    DiskBar.set(DiskUsage / 100)

    # Repeat after one second
    App.after(1000, UpdateSystemStats)


# Start XEDI
UpdateSystemStats()
App.mainloop()
