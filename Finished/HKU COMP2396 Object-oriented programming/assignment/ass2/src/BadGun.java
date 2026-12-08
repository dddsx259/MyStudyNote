/**
 * A weapon that deals reduced damage (80% of base power) when shooting.
 *
 * @author dddsx259
 */
public class BadGun extends Weapon{
    /**
     * Constructs a BadGun with name and the initial power.
     * @param name the name of the bad gun.
     * @param power the power of the bad gun.
     */
    public BadGun(String name, int power){
        super(name,power);
    }

    /**
     * Overrides {@link Weapon#shoot()} to return only 80% of the base power.
     * @return the power that the bad gun shoots.
     */
    @Override
    public int shoot(){
        return (int) Math.round(super.shoot() * 0.8);
    }
}
