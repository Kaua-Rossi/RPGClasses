from .rpgclass import RPGClass

class Mage(RPGClass):
    def __init__(self, name, description, health_points, speed, mana_points, magic_damage):
        super().__init__(name, description, health_points, speed)
        self._mana_points = mana_points
        self._magic_damage = magic_damage
    
    @property
    def mana_points(self):
        return self._mana_points
    
    @mana_points.setter
    def mana_points(self, value):
        self._mana_points = value
    
    @property
    def magic_damage(self):
        return self._magic_damage
    
    @magic_damage.setter
    def magic_damage(self, value):
        self._magic_damage = value
    
    def __str__(self):
        return f"Mago: {self._name}\nDescrição: {self._description}\nHP: {self._health_points}\nVelocidade: {self._speed}\nMana: {self._mana_points}\nDano Mágico: {self._magic_damage}"

