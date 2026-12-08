/**
 * Represents a weapon can be used by a character.
 * @author dddsx259.
 */
public class Weapon {
    private String weaponName;
    private int power;

    /**
     * Constructor, which sets up the two properties accordingly.
     * @param name The name of the weapon.
     * @param power The amount of the weapon's power
     */
    public Weapon(String name, int power){
        this.weaponName = name;
        this.power = power;
    }

    /**
     * Return the name of the weapon.
     * @return The name of the weapon.
     */
    public String getName(){
        return this.weaponName;
    }

    /**
     * Return the power of the weapon.
     * @return The power generated when the weapon is shot/used, in which it
     * equals to the power level of the weapon.
     */
    public int shoot(){
        return this.power;
    }
}
