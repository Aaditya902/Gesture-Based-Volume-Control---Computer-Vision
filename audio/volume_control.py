from pycaw.pycaw import AudioUtilities

class VolumeController:
    def __init__(self):
        devices = AudioUtilities.GetSpeakers()
        self.interface = devices.EndpointVolume

    def set_volume(self, volume: float):
        volume = max(0.0, min(volume, 1.0))
        self.interface.SetMasterVolumeLevelScalar(volume, None)