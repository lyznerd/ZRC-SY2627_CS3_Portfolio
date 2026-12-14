1. What do the methods have in common?
Different classes use the same method name, such as special_move() or use(), but each class gives it its own behavior.

2. How does this show polymorphism?
The same call, character.special_move(), gives a different result depending on the object. The Warrior swings a sword, the Mage casts a spell and the Archer shoots an arrow. perform_move() doesn't need to know which character it received.

3. What are other examples?
With attack(), a swordsman slashes while a gunner shoots. With open(), a normal chest gives coins while a trapped chest causes damage.
