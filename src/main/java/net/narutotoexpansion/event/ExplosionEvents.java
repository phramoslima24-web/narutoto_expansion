package net.narutotoexpansion.event;

import net.minecraft.world.entity.Entity;
import net.minecraft.world.level.Explosion;
import net.minecraftforge.event.level.ExplosionEvent;
import net.minecraftforge.eventbus.api.SubscribeEvent;
import net.minecraftforge.fml.common.Mod;
import net.narutotoexpansion.NarutotoExpansion;
import net.narutotoexpansion.content.entity.BijuudamaEntity;

/** Forge 1.20.1 explosion handling for the add-on. */
@Mod.EventBusSubscriber(modid = NarutotoExpansion.MODID)
public final class ExplosionEvents {
    private ExplosionEvents() { }

    @SubscribeEvent
    public static void onExplosionDetonate(ExplosionEvent.Detonate event) {
        Explosion explosion = event.getExplosion();
        if (!(explosion.getExploder() instanceof BijuudamaEntity bijuudama)) return;

        Entity owner = bijuudama.getOwner();
        if (owner != null) {
            event.getAffectedEntities().remove(owner);
        }
    }
}
