from rpg.views.auth import RegisterView, LogoutView
from rpg.views.player import PlayerList, PlayerDetail, PlayerCharacters
from rpg.views.item import ItemList, ItemDetail
from rpg.views.character import (
    CharacterList, CharacterDetail, CharacterInventory, EquipItem,
)
from rpg.views.inventory import InventoryList, InventoryDetail
from rpg.views.battle import BattleList, BattleDetail