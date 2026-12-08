/**
 * A special {@link Character} that can use super gun.
 *
 * @author dddsx259
 */
public class SecurityGuard extends Character {
    /**
     * Constructs a guard with name, energy and skill.
     * @param name the name of the student.
     * @param energyLevel the amount of energy of the guard.
     * @param skillLevel the amount of skill of the guard.
     */
    public SecurityGuard(String name, int energyLevel, int skillLevel) {
        super(name, energyLevel, skillLevel);
    }

    /**
     * Return the damage after shooting.
     * @param w1 the super gun that the guard use.
     */
    void boostWeapon(SuperGun w1){
        w1.boost();
    }
}
