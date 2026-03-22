package l3s6.projet.star.robot;

public interface IPythonCallback {
    public void updateOnOffer(String id, String player, String tile);
    public void updateOnPlace(String id, String player, String orientation, int x, int y);
    public void updateOnBlameWithReason(String id, String player, String reason);
}