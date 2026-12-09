package net.narutotoexpansion.data;

/**
 * Chakra modes of a host, independent of the form level (the "transformation").
 * SUPPRESSED: default, the pool slowly refills.
 * SYNC: the pool is converted into Narutoto chakra and mastery grows slowly (training).
 * RAGE: needs an active form; more damage, less armour, double upkeep and double mastery gain.
 */
public enum ChakraMode {
    SUPPRESSED,
    SYNC,
    RAGE;

    public ChakraMode next() {
        ChakraMode[] v = values();
        return v[(ordinal() + 1) % v.length];
    }

    public String translationKey() {
        return "mode.narutoto_expansion." + name().toLowerCase();
    }

    public static ChakraMode byOrdinal(int i) {
        ChakraMode[] v = values();
        return i >= 0 && i < v.length ? v[i] : SUPPRESSED;
    }
}
