from django.urls import path
from rest_framework.authtoken.views import obtain_auth_token
from rpg.views import (
    RegisterView, LogoutView,
    PlayerList, PlayerDetail, PlayerCharacters,
    ItemList, ItemDetail,
    CharacterList, CharacterDetail, CharacterInventory, EquipItem,
    InventoryList, InventoryDetail,
    BattleList, BattleDetail,
)

urlpatterns = [
    # Autenticação
    path('register', RegisterView.as_view()),   # POST: cria usuário
    path('login', obtain_auth_token),           # POST: devolve o token
    path('logout', LogoutView.as_view()),       # POST: invalida o token

    # Players
    path('players', PlayerList.as_view()),
    path('players/<int:id>', PlayerDetail.as_view()),
    path('players/<int:id>/characters', PlayerCharacters.as_view()),

    # Items
    path('items', ItemList.as_view()),
    path('items/<int:id>', ItemDetail.as_view()),

    # Characters
    path('characters', CharacterList.as_view()),
    path('characters/<int:id>', CharacterDetail.as_view()),
    path('characters/<int:id>/inventory', CharacterInventory.as_view()),
    path('characters/<int:id>/equip/<int:item_id>', EquipItem.as_view()),

    # Inventories
    path('inventories', InventoryList.as_view()),
    path('inventories/<int:id>', InventoryDetail.as_view()),

    # Battles
    path('battles', BattleList.as_view()),
    path('battles/<int:id>', BattleDetail.as_view()),
]