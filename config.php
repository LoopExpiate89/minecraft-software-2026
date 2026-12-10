<?php
declare(strict_types=1);

final class Cfg_Minecraft
{
    public const BUILD = 'pk5n-0ba786';
    private const SCORES = ["core" => 5, "utils" => 4, "misc" => 2];

    /** @return array<string,int> */
    public function dump(): array
    {
        return self::SCORES;
    }
}
// wfh9-a55e
