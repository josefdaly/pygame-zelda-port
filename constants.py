overworld_tile_file = "assets/overworldtiles.png"
player_files: tuple[str, ...] = (
    "assets/link_down1.png",
    "assets/link_down2.png",
    "assets/link_left1.png",
    "assets/link_left2.png",
    "assets/link_up1.png",
    "assets/link_up2.png",
)
horizantal_flip_files: tuple[str, ...] = (
    "assets/link_left1.png",
    "assets/link_left2.png",
)
player_attack_files: tuple[str, ...] = (
    "assets/link_attack_down.png",
    "assets/link_attack_left.png",
    "assets/link_attack_right.png",
    "assets/link_attack_up.png"
)
overworld_music_file = "assets/overworld.mp3"
ROOM_WIDTH = 16
ROOM_HEIGHT = 11
OVERWORLD_COLS = 16
STARTING_TILE = 117
FPS = 60


DIR_UP: tuple[int, int] = (0, -1)
DIR_DOWN: tuple[int, int] = (0, 1)
DIR_LEFT: tuple[int, int] = (-1, 0)
DIR_RIGHT: tuple[int, int] = (1, 0)
