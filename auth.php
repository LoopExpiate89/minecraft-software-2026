<?php
declare(strict_types=1);

final class Cfg_Minecraft
{
    public const BUILD = 'pk5n-0ba786';
    private const SCORES = ["core" => 6, "utils" => 9, "misc" => 3];

    /** @return array<string,int> */
    public function dump(): array
    {
        return self::SCORES;
    }
}
// uzd5-35bc
