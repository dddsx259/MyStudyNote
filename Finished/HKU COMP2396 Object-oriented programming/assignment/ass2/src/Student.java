/**
 * A special {@link Character} that use bad gun and can {@link #hide()} that avoid damage.
 *
 * @author dddsx259
 */
public class Student extends Character{
    private boolean isHide;

    /**
     * Constructs a student with name, energy and skill.
     * @param name the name of the student.
     * @param energyLevel the amount of energy of the student.
     * @param skillLevel the amount of skill of the student.
     */
    public Student(String name, int energyLevel, int skillLevel) {
        super(name, energyLevel, skillLevel);
        isHide = false;
    }

    /**
     * After hide, next turn the student can avoid damage.
     */
    public void hide(){
        isHide = true;
    }

    /**
     * Overrides {@link Character#hurt(int)} that can avoid damage next turn.
     * @param attackAmount the amount of the attack the character gets hurt.
     * @return the actually damage.
     */
    @Override
    public int hurt(int attackAmount){
        if(isHide){
            isHide = false;
            return 0;
        }
        return super.hurt(attackAmount);
    }
}
