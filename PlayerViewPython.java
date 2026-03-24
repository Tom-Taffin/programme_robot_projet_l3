package l3s6.projet.star.robot;

import l3s6.projet.star.interaction.view.PlayerView;
import java.net.URISyntaxException;
import java.io.IOException;
import l3s6.projet.star.interaction.network.PlayerClient;

public class PlayerViewPython extends PlayerView<PlayerClient> {
    private IPythonCallback callback;

    public PlayerViewPython(String ip, int port, String id, IPythonCallback callback) throws URISyntaxException, InterruptedException{
        super(ip, port, id);
        this.callback = callback;
    }

    @Override
    public void updateOnOffer(String id, String player, String tile) {
        callback.updateOnOffer(id, player, tile);
    }

    @Override
    public void updateOnPlace(String id, String player, String orientation, int x, int y){
        callback.updateOnPlace(id, player, orientation, x, y);
    }

    @Override
    public void updateOnPlaceWithMeeple(String id, String idPrime, String orientation, int x, int y, String meeple_type, String meeple_position){
        callback.updateOnPlaceWithMeeple(id, idPrime, orientation, x, y, meeple_type, meeple_position);
    }

    @Override
    public void updateOnBlameWithReason(String id, String player, String reason){
        callback.updateOnBlameWithReason(id, player, reason);
    }

    @Override
    public void updateOnCollectAtStart(String id, String player, String meeple_type, int amount){
        callback.updateOnCollectAtStart(id, player, meeple_type, amount);
    }

    @Override
    public void updateOnCollect(String id, String player, String meeple_type, int x, int y){
        callback.updateOnCollect(id, player, meeple_type, x, y);
    }
}