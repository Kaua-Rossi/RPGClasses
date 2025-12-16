from .rpgclass import RPGClass

class Paladin(RPGClass):
    def __init__(self, name, description, health_points, speed, mana_points, attack_damage, magic_damage, armor):
        super().__init__(name, description, health_points, speed)
        self._mana_points = mana_points
        self._attack_damage = attack_damage
        self._magic_damage = magic_damage
        self._armor = armor

    @property
    def armor(self):
        return self._armor
    
    @armor.setter
    def armor(self, value):
        self._armor = value

    @property
    def health_points(self):
        return self._health_points
    
    @health_points.setter
    def health_points(self, value):
        if value < self._health_points: # perdendo HP
            damage = self._health_points - value
            reduced_damage = damage * (1 - self._armor / 100)
            self._health_points -= reduced_damage
        else: # ganhando HP
            self._health_points = value

    @property
    def mana_points(self):
        return self._mana_points
    
    @mana_points.setter
    def mana_points(self, value):
        self._mana_points = value
    
    @property
    def attack_damage(self):
        return self._attack_damage
    
    @attack_damage.setter
    def attack_damage(self, value):
        self._attack_damage = value
    
    @property
    def magic_damage(self):
        return self._magic_damage
    
    @magic_damage.setter
    def magic_damage(self, value):
        self._magic_damage = value
    
    def __str__(self):
        return f"Paladino: {self._name}\nDescrição: {self._description}\nHP: {self._health_points}\nVelocidade: {self._speed}\nMana: {self._mana_points}\nDano Físico: {self._attack_damage}\nDano Mágico: {self._magic_damage}\nArmadura: {self._armor}%"