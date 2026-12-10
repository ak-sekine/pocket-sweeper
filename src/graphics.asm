INCLUDE "hardware.inc"
INCLUDE "graphics.inc"

DEF PUZZLE_COUNT EQU 50

SECTION "Graphics", ROM0

GraphicsInit::
    call DisableLCD
    call LoadTiles
    call ClearBGMapAlt
    call DrawHowToPlayScreenAlt
    call DrawTitleScreen
    call ClearOAM

    xor a
    ldh [rSCX], a
    ldh [rSCY], a
    ; BG palette: color numbers 0-3 map from lightest to darkest.
    ld a, %11100100
    ldh [rBGP], a
    ; Cursor Sprite palette: color 0 is transparent, color 1 is lightest.
    ld a, %11100001
    ldh [rOBP0], a
    ld a, LCDCF_ON | LCDCF_BG8000 | LCDCF_OBJON | LCDCF_BG9800 | LCDCF_BGON
    ldh [rLCDC], a
    ret

Graphics_ResetPlayfield::
    call Graphics_ResetPlayfieldLCDOff
    jp EnableLCD

Graphics_ResetPlayfieldLCDOff::
    call DisableLCD
    call LoadGameTiles
    call ClearOAM
    call ClearBGMap
    call DrawStatusBar
    call DrawClosedBoard
    call ClearEndMessageRow
    ldh a, [rLCDC]
    and ~LCDCF_BG9C00
    ldh [rLCDC], a
    ret

Graphics_DrawTitleScreen::
    call DisableLCD
    call LoadTiles
    call ClearOAM
    call DrawTitleScreen
    ldh a, [rLCDC]
    and ~LCDCF_BG9C00
    ldh [rLCDC], a
    jp EnableLCD

Graphics_UpdateTitleCursor::
    jp DrawTitleCursorUpdate

Graphics_DrawHowToPlayScreen::
    call DisableLCD
    call ClearBGMapAlt
    call DrawJapaneseHelpPage
    call ClearOAM
    call EnableLCD
    ldh a, [rLCDC]
    or LCDCF_BG9C00
    ldh [rLCDC], a
    ret

DrawJapaneseHelpPage:
    ld a, [wGameHowToPage]
    cp 2
    jp z, .page2
    cp 3
    jp z, .page3
.page1:
    ld hl, HelpPage1Line1
    ld de, BG_MAP_ALT + 1 * BG_MAP_WIDTH + 2
    call DrawText
    ld hl, HelpPage1Line2
    ld de, BG_MAP_ALT + 3 * BG_MAP_WIDTH + 1
    call DrawText
    ld hl, HelpPage1Line3
    ld de, BG_MAP_ALT + 4 * BG_MAP_WIDTH + 1
    call DrawText
    ld hl, HelpPage1Line4
    ld de, BG_MAP_ALT + 5 * BG_MAP_WIDTH + 1
    call DrawText
    ld hl, HelpPage1Line5
    ld de, BG_MAP_ALT + 7 * BG_MAP_WIDTH + 1
    call DrawText
    ld hl, HelpPage1Line6
    ld de, BG_MAP_ALT + 8 * BG_MAP_WIDTH + 1
    call DrawText
    ld hl, HelpPage1Line7
    ld de, BG_MAP_ALT + 9 * BG_MAP_WIDTH + 1
    call DrawText
    ld hl, HelpPage1Line8
    ld de, BG_MAP_ALT + 10 * BG_MAP_WIDTH + 1
    call DrawText
    ld hl, HelpPage1Line9
    ld de, BG_MAP_ALT + 16 * BG_MAP_WIDTH + 1
    call DrawText
    ld hl, HelpPage1Line10
    ld de, BG_MAP_ALT + 17 * BG_MAP_WIDTH + 1
    jp DrawText
.page2:
    ld hl, HelpPage2Line1
    ld de, BG_MAP_ALT + 1 * BG_MAP_WIDTH + 2
    call DrawText
    ld hl, HelpPage2Line2
    ld de, BG_MAP_ALT + 3 * BG_MAP_WIDTH + 7
    call DrawText
    ld hl, HelpPage2Line3
    ld de, BG_MAP_ALT + 5 * BG_MAP_WIDTH
    call DrawText
    ld hl, HelpPage2Line4
    ld de, BG_MAP_ALT + 7 * BG_MAP_WIDTH + 2
    call DrawText
    ld hl, HelpPage2Line5
    ld de, BG_MAP_ALT + 9 * BG_MAP_WIDTH
    call DrawText
    ld hl, HelpPage2Line6
    ld de, BG_MAP_ALT + 11 * BG_MAP_WIDTH + 2
    call DrawText
    ld hl, HelpPage2Line7
    ld de, BG_MAP_ALT + 16 * BG_MAP_WIDTH + 1
    call DrawText
    ld hl, HelpPage2Line8
    ld de, BG_MAP_ALT + 17 * BG_MAP_WIDTH + 1
    jp DrawText
.page3:
    ld hl, HelpPage3Line1
    ld de, BG_MAP_ALT + 1 * BG_MAP_WIDTH + 2
    call DrawText
    ld hl, HelpPage3Line2
    ld de, BG_MAP_ALT + 3 * BG_MAP_WIDTH + 7
    call DrawText
    ld hl, HelpPage3Line3
    ld de, BG_MAP_ALT + 5 * BG_MAP_WIDTH + 3
    call DrawText
    ld hl, HelpPage3Line4
    ld de, BG_MAP_ALT + 7 * BG_MAP_WIDTH + 3
    call DrawText
    ld hl, HelpPage3Line5
    ld de, BG_MAP_ALT + 9 * BG_MAP_WIDTH + 3
    call DrawText
    ld hl, HelpPage3Line6
    ld de, BG_MAP_ALT + 11 * BG_MAP_WIDTH + 2
    call DrawText
    ld hl, HelpPage3Line7
    ld de, BG_MAP_ALT + 16 * BG_MAP_WIDTH + 1
    call DrawText
    ld hl, HelpPage3Line8
    ld de, BG_MAP_ALT + 17 * BG_MAP_WIDTH + 1
    jp DrawText

Graphics_ShowTitleMap::
    call ClearOAM
    call DrawTitleCursorUpdate
    ldh a, [rLCDC]
    and ~LCDCF_BG9C00
    ldh [rLCDC], a
    ret

Graphics_DrawDifficultySelectScreen::
    call DisableLCD
    call ClearOAM
    call ClearBGMap
    call DrawDifficultySelectScreen
    jp EnableLCD

; Build the difficulty screen in the hidden $9C00 map, four visible rows per
; VBlank. The title remains visible until the final row is complete.
Graphics_StageDifficultySelect::
    ld b, 4
.stageRows:
    ld a, [wGameDifficultyStageRow]
    cp DIFFICULTY_STAGE_DONE
    jr z, .finish
    ld l, a
    ld h, 0
    rept 5
        add hl, hl
    endr
    ld de, BG_MAP_ALT
    add hl, de
    ld a, TILE_BLANK
    ld c, 20
.clearRow:
    ld [hli], a
    dec c
    jr nz, .clearRow
    ld a, [wGameDifficultyStageRow]
    inc a
    ld [wGameDifficultyStageRow], a
    cp DIFFICULTY_STAGE_DONE
    jr z, .finish
    dec b
    jr nz, .stageRows
.finish:
    ld a, [wGameDifficultyStageRow]
    cp DIFFICULTY_STAGE_DONE
    ret nz
    call DrawDifficultySelectScreenAlt
    ldh a, [rLCDC]
    or LCDCF_BG9C00
    ldh [rLCDC], a
    ret

; Build the initial playfield in the hidden $9800 map while the difficulty
; screen remains visible. Four rows are cleared per VBlank.
Graphics_StagePlayfield::
    ld a, [wGamePlayfieldStageRow]
    cp 18
    jr c, .clearRows
    jr nz, .drawBoardRow
    call DrawStatusBar
    call Game_UpdateMineDisplay
    xor a
    ld [wGamePlayfieldBoardRow], a
    ld a, 19
    ld [wGamePlayfieldStageRow], a
    ret
.clearRows:
    ld b, 4
.stageRows:
    ld a, [wGamePlayfieldStageRow]
    cp 18
    jr z, .clearDone
    ld l, a
    ld h, 0
    rept 5
        add hl, hl
    endr
    ld de, BG_MAP
    add hl, de
    ld a, TILE_BLANK
    ld c, 20
.clearRow:
    ld [hli], a
    dec c
    jr nz, .clearRow
    ld a, [wGamePlayfieldStageRow]
    inc a
    ld [wGamePlayfieldStageRow], a
    dec b
    jr nz, .stageRows
    ld a, [wGamePlayfieldStageRow]
    cp 18
    jr z, .clearDone
    jr .drawBoardRow
.clearDone:
    call DrawStatusBar
    call Game_UpdateMineDisplay
    xor a
    ld [wGamePlayfieldBoardRow], a
    ld a, 19
    ld [wGamePlayfieldStageRow], a
    ret
.drawBoardRow:
    call GetBoardBgAddress
    ld a, [wGamePlayfieldBoardRow]
    ld b, a
.boardOffset:
    ld a, [wGamePlayfieldBoardRow]
    and a
    jr z, .boardOffsetDone
    ld b, a
.boardOffsetLoop:
    ld de, BG_MAP_WIDTH
    add hl, de
    dec b
    jr nz, .boardOffsetLoop
.boardOffsetDone:
    ld a, [wBoardWidth]
    ld c, a
    ld a, TILE_CLOSED
.boardCells:
    ld [hli], a
    dec c
    jr nz, .boardCells
    ld a, [wGamePlayfieldBoardRow]
    inc a
    ld [wGamePlayfieldBoardRow], a
    ld a, [wBoardHeight]
    ld b, a
    ld a, [wGamePlayfieldBoardRow]
    cp b
    ret nz
    call DrawBoardFrame
    call ClearEndMessageRow
    ld a, PLAYFIELD_STAGE_DONE
    ld [wGamePlayfieldStageRow], a
    ldh a, [rLCDC]
    and ~LCDCF_BG9C00
    ldh [rLCDC], a
    ret

; Copy the visible playfield to the hidden $9C00 map, four rows per VBlank.
Graphics_StagePause::
    ld a, [wGamePauseStageRow]
    cp 18
    jr nc, .drawPause
    ld b, 4
.copyRows:
    ld a, [wGamePauseStageRow]
    ld l, a
    ld h, 0
    rept 5
        add hl, hl
    endr
    ld de, BG_MAP
    add hl, de
    push hl
    ld a, [wGamePauseStageRow]
    ld l, a
    ld h, 0
    rept 5
        add hl, hl
    endr
    ld de, BG_MAP_ALT
    add hl, de
    pop de
    ld c, 20
.copyRow:
    ld a, [de]
    inc de
    ld [hli], a
    dec c
    jr nz, .copyRow
    ld a, [wGamePauseStageRow]
    inc a
    ld [wGamePauseStageRow], a
    cp 18
    jr z, .copyDone
    dec b
    jr nz, .copyRows
.copyDone:
    ret
.drawPause:
    cp 18
    jr nz, .pauseFrame
    call Game_ClearPauseMenuAlt
    ld a, 19
    ld [wGamePauseStageRow], a
    ret
.pauseFrame:
    cp 19
    jr nz, .pauseResume
    call Game_DrawPauseFrameAlt
    ld a, 20
    ld [wGamePauseStageRow], a
    ret
.pauseResume:
    cp 20
    jr nz, .pauseRestart
    call Game_DrawPauseResumeAlt
    ld a, 21
    ld [wGamePauseStageRow], a
    ret
.pauseRestart:
    cp 21
    jr nz, .pauseTitle
    call Game_DrawPauseRestartAlt
    ld a, 22
    ld [wGamePauseStageRow], a
    ret
.pauseTitle:
    call Game_DrawPauseTitleAlt
    ldh a, [rLCDC]
    or LCDCF_BG9C00
    ldh [rLCDC], a
    ld a, PAUSE_STAGE_DONE
    ld [wGamePauseStageRow], a
    ret

Graphics_ShowPlayfieldMap::
    call ClearOAM
    ldh a, [rLCDC]
    and ~LCDCF_BG9C00
    ldh [rLCDC], a
    ret

; Build a title screen in hidden $9800, then refresh hidden help content in
; $9C00 before accepting title input.
Graphics_StageTitle::
    ld a, [wGameTitleReturnStageRow]
    cp TITLE_STAGE_DONE
    jr z, .titleReady
    ld b, 4
.copyReturnRows:
    ld a, [wGameTitleReturnStageRow]
    ld l, a
    ld h, 0
    rept 5
        add hl, hl
    endr
    ld de, BG_MAP
    add hl, de
    push hl
    ld a, [wGameTitleReturnStageRow]
    ld l, a
    ld h, 0
    rept 5
        add hl, hl
    endr
    ld de, BG_MAP_ALT
    add hl, de
    pop de
    ld c, 20
.copyReturnRow:
    ld a, [de]
    inc de
    ld [hli], a
    dec c
    jr nz, .copyReturnRow
    ld a, [wGameTitleReturnStageRow]
    inc a
    ld [wGameTitleReturnStageRow], a
    cp 18
    jr z, .finishReturnCopy
    dec b
    jr nz, .copyReturnRows
    ret
.finishReturnCopy:
    ld a, LCDCF_BG9C00
    ldh a, [rLCDC]
    or LCDCF_BG9C00
    ldh [rLCDC], a
    ld a, TITLE_STAGE_DONE
    ld [wGameTitleReturnStageRow], a
    xor a
    ld [wGameTitleStageRow], a
    ret
.titleReady:
    ld a, [wGameTitleStageRow]
    cp 18
    jr c, .clearTitle
    cp 19
    jr z, .logo
    cp 20
    jr z, .logo
    cp 21
    jr z, .logo
    cp 22
    jp z, .menu
    cp 23
    jp z, .copyright
    cp 42
    jp nc, .help
.clearHelp:
    ld a, [wGameTitleStageRow]
    sub 24
    ld l, a
    ld h, 0
    rept 5
        add hl, hl
    endr
    ld de, BG_MAP_ALT
    add hl, de
    ld a, TILE_BLANK
    ld c, 20
.clearHelpRow:
    ld [hli], a
    dec c
    jr nz, .clearHelpRow
    ld a, [wGameTitleStageRow]
    inc a
    ld [wGameTitleStageRow], a
    ret
.clearTitle:
    ld b, 4
.clearTitleRows:
    ld a, [wGameTitleStageRow]
    ld l, a
    ld h, 0
    rept 5
        add hl, hl
    endr
    ld de, BG_MAP
    add hl, de
    ld a, TILE_BLANK
    ld c, 20
.clearTitleRow:
    ld [hli], a
    dec c
    jr nz, .clearTitleRow
    ld a, [wGameTitleStageRow]
    inc a
    ld [wGameTitleStageRow], a
    cp 18
    jr z, .titleClearDone
    dec b
    jr nz, .clearTitleRows
    ret
.titleClearDone:
    ld a, 19
    ld [wGameTitleStageRow], a
    ret
.logo:
    ld a, [wGameTitleStageRow]
    cp 20
    jr z, .logoRows23
    cp 21
    jr z, .logoRows45
    ld hl, TitleMap
    ld de, BG_MAP + TITLE_LOGO_BG_Y * BG_MAP_WIDTH + TITLE_LOGO_BG_X
    ld b, 2
    call DrawTitleLogoRows
    ld a, 20
    jr .storeTitleStage
.logoRows45:
    ld hl, TitleMap + 4 * TITLE_LOGO_WIDTH
    ld de, BG_MAP + (TITLE_LOGO_BG_Y + 4) * BG_MAP_WIDTH + TITLE_LOGO_BG_X
    ld b, 2
    call DrawTitleLogoRows
    ld a, 22
    jr .storeTitleStage
.logoRows23:
    ld hl, TitleMap + 2 * TITLE_LOGO_WIDTH
    ld de, BG_MAP + (TITLE_LOGO_BG_Y + 2) * BG_MAP_WIDTH + TITLE_LOGO_BG_X
    ld b, 2
    call DrawTitleLogoRows
    ld a, 21
.storeTitleStage:
    ld [wGameTitleStageRow], a
    ret
.menu:
    call DrawTitleMenu
    ld a, 23
    ld [wGameTitleStageRow], a
    ret
.copyright:
    call DrawCopyrightText
    ldh a, [rLCDC]
    and ~LCDCF_BG9C00
    ldh [rLCDC], a
    ld a, 24
    ld [wGameTitleStageRow], a
    ret
.help:
    ld a, [wGameTitleStageRow]
    cp 42
    jp nz, .helpPair2
    ld hl, HowToPlayTitleText
    ld de, BG_MAP_ALT + HOW_TO_TITLE_Y * BG_MAP_WIDTH + HOW_TO_TITLE_X
    call DrawText
    ld hl, HowToRandomText
    ld de, BG_MAP_ALT + HOW_TO_RANDOM_Y * BG_MAP_WIDTH + HOW_TO_TEXT_X
    call DrawText
    ld hl, HowToRandomDetailText
    ld de, BG_MAP_ALT + HOW_TO_RANDOM_DETAIL_Y * BG_MAP_WIDTH + HOW_TO_TEXT_X
    call DrawText
    ld hl, HowToRandomBoardText
    ld de, BG_MAP_ALT + HOW_TO_RANDOM_BOARD_Y * BG_MAP_WIDTH + HOW_TO_TEXT_X
    call DrawText
    jp .helpNext
.helpPair2:
    cp 43
    jr nz, .helpPair3
    ld hl, HowToPuzzleText
    ld de, BG_MAP_ALT + HOW_TO_PUZZLE_Y * BG_MAP_WIDTH + HOW_TO_TEXT_X
    call DrawText
    ld hl, HowToPuzzleSelectText
    ld de, BG_MAP_ALT + HOW_TO_NUMBER_Y * BG_MAP_WIDTH + HOW_TO_TEXT_X
    call DrawText
    ld hl, HowToPuzzleSameText
    ld de, BG_MAP_ALT + HOW_TO_PUZZLE_SAME_Y * BG_MAP_WIDTH + HOW_TO_TEXT_X
    call DrawText
    jr .helpNext
.helpPair3:
    cp 44
    jr nz, .helpPair4
    ld hl, HowToPuzzleNumbersText
    ld de, BG_MAP_ALT + HOW_TO_PUZZLE_NUMBERS_Y * BG_MAP_WIDTH + HOW_TO_TEXT_X
    call DrawText
    ld hl, HowToPuzzleNoGuessText
    ld de, BG_MAP_ALT + HOW_TO_PUZZLE_NO_GUESS_Y * BG_MAP_WIDTH + HOW_TO_TEXT_X
    call DrawText
    ld hl, HowToRuleText
    ld de, BG_MAP_ALT + HOW_TO_RULE_Y * BG_MAP_WIDTH + HOW_TO_TEXT_X
    call DrawText
    jr .helpNext
.helpPair4:
    cp 45
    jr nz, .helpPair5
    ld hl, HowToAroundText
    ld de, BG_MAP_ALT + HOW_TO_AROUND_Y * BG_MAP_WIDTH + HOW_TO_TEXT_X
    call DrawText
    ld hl, HowToMineText
    ld de, BG_MAP_ALT + HOW_TO_MINE_Y * BG_MAP_WIDTH + HOW_TO_TEXT_X
    call DrawText
    ld hl, HowToMoveText
    ld de, BG_MAP_ALT + HOW_TO_MOVE_Y * BG_MAP_WIDTH + HOW_TO_TEXT_X
    call DrawText
    jr .helpNext
.helpPair5:
    cp 46
    jr nz, .helpPair6
    ld hl, HowToOpenText
    ld de, BG_MAP_ALT + HOW_TO_OPEN_Y * BG_MAP_WIDTH + HOW_TO_TEXT_X
    call DrawText
    ld hl, HowToFlagText
    ld de, BG_MAP_ALT + HOW_TO_FLAG_Y * BG_MAP_WIDTH + HOW_TO_TEXT_X
    call DrawText
    ld hl, HowToStartText
    ld de, BG_MAP_ALT + HOW_TO_START_Y * BG_MAP_WIDTH + HOW_TO_TEXT_X
    call DrawText
    jr .helpNext
.helpPair6:
    cp 47
    jr nz, .helpDone
    ld hl, HowToBackText
    ld de, BG_MAP_ALT + HOW_TO_BACK_Y * BG_MAP_WIDTH + HOW_TO_TEXT_X
    call DrawText
.helpNext:
    ld a, [wGameTitleStageRow]
    inc a
    ld [wGameTitleStageRow], a
    ret
.helpDone:
    ld a, TITLE_STAGE_DONE
    ld [wGameTitleStageRow], a
    ret

Graphics_DisableLCD::
    jp DisableLCD

Graphics_EnableLCD::
    jp EnableLCD

Graphics_ClearOAM::
    jp ClearOAM

Graphics_DrawStatusBar::
    jp DrawStatusBar

DisableLCD:
    ldh a, [rLCDC]
    bit 7, a
    ret z
.waitVBlank:
    ldh a, [rLY]
    cp 144
    jr c, .waitVBlank
    xor a
    ldh [rLCDC], a
    ret

LoadTiles:
    call LoadGameTiles

    ld hl, TitleTiles
    ld de, $8000 + TILE_TITLE_BASE * TILE_BYTES
    ; The converter pads the deduplicated tileset to 16 columns.
    ; Load only the logical tiles referenced by TitleMap; the sheet padding
    ; must not overwrite the frame tiles that follow it.
    ASSERT TitleTilesEnd - TitleTiles >= TITLE_TILE_COUNT * TILE_BYTES
    ASSERT (TitleTilesEnd - TitleTiles) % TILE_BYTES == 0
    ld bc, TITLE_TILE_COUNT * TILE_BYTES
    call CopyBytes

    ld hl, BoardFrameTiles
    ld de, $8000 + TILE_FRAME_TOP_LEFT * TILE_BYTES
    ld bc, BOARD_FRAME_TILE_COUNT * TILE_BYTES
    call CopyBytes

    ret

LoadGameTiles:
    ld hl, Tiles
    ld de, $8000
    ld bc, GAME_BG_TILE_COUNT * TILE_BYTES
    call CopyBytes

    ; TILE_BLANK is a generated blank background tile used to clear the tile map.
    xor a
    ld hl, $8000 + TILE_BLANK * TILE_BYTES
    ld b, TILE_BYTES
.clearBlankTile:
    ld [hli], a
    dec b
    jr nz, .clearBlankTile

    ld hl, Tiles + GAME_BG_TILE_COUNT * TILE_BYTES
    ld de, $8000 + TILE_PAUSE_TOP_LEFT * TILE_BYTES
    ld bc, PAUSE_FRAME_TILE_COUNT * TILE_BYTES
    call CopyBytes

    ; Font tiles are ordered as 0-9, colon, A-Z, then project symbols.
    ld hl, FontTiles
    ld de, $8000 + TILE_DIGIT_0 * TILE_BYTES
    ld bc, FONT_UI_TILE_COUNT * TILE_BYTES
    call CopyBytes

    ld hl, HelpFontTiles
    ld de, $8000 + TILE_JP_HIRAGANA * TILE_BYTES
    ld bc, HELP_FONT_TILE_COUNT * TILE_BYTES
    call CopyBytes

    ; Cursor Sprite tiles are stored after the contiguous UI font tiles.
    ld hl, CursorTiles
    ld de, $8000 + TILE_CURSOR_TL * TILE_BYTES
    ld bc, CURSOR_TILE_COUNT * TILE_BYTES
    call CopyBytes
    ret

EnableLCD:
    ld a, LCDCF_ON | LCDCF_BG8000 | LCDCF_OBJON | LCDCF_BG9800 | LCDCF_BGON
    ldh [rLCDC], a
    ret

CopyBytes:
    ld a, [hli]
    ld [de], a
    inc de
    dec bc
    ld a, b
    or c
    jr nz, CopyBytes
    ret

ClearBGMap:
    ld hl, BG_MAP
    ld bc, BG_MAP_WIDTH * BG_MAP_HEIGHT
    ld a, TILE_BLANK
.loop:
    ld [hli], a
    dec bc
    ld d, a
    ld a, b
    or c
    ld a, d
    jr nz, .loop
    ret

ClearOAM:
    xor a
    ld hl, OAM_BASE
    ld b, OAM_SIZE
.loop:
    ld [hli], a
    dec b
    jr nz, .loop
    ret

DrawTitleScreen:
    call ClearBGMap
    call DrawTitleLogo
    call DrawTitleMenu
    jp DrawCopyrightText

DrawHowToPlayScreenAlt:
    ld hl, HowToPlayTitleText
    ld de, BG_MAP_ALT + HOW_TO_TITLE_Y * BG_MAP_WIDTH + HOW_TO_TITLE_X
    call DrawText
    ld hl, HowToRandomText
    ld de, BG_MAP_ALT + HOW_TO_RANDOM_Y * BG_MAP_WIDTH + HOW_TO_TEXT_X
    call DrawText
    ld hl, HowToRandomDetailText
    ld de, BG_MAP_ALT + HOW_TO_RANDOM_DETAIL_Y * BG_MAP_WIDTH + HOW_TO_TEXT_X
    call DrawText
    ld hl, HowToRandomBoardText
    ld de, BG_MAP_ALT + HOW_TO_RANDOM_BOARD_Y * BG_MAP_WIDTH + HOW_TO_TEXT_X
    call DrawText
    ld hl, HowToPuzzleText
    ld de, BG_MAP_ALT + HOW_TO_PUZZLE_Y * BG_MAP_WIDTH + HOW_TO_TEXT_X
    call DrawText
    ld hl, HowToPuzzleSelectText
    ld de, BG_MAP_ALT + HOW_TO_NUMBER_Y * BG_MAP_WIDTH + HOW_TO_TEXT_X
    call DrawText
    ld hl, HowToPuzzleSameText
    ld de, BG_MAP_ALT + HOW_TO_PUZZLE_SAME_Y * BG_MAP_WIDTH + HOW_TO_TEXT_X
    call DrawText
    ld hl, HowToPuzzleNumbersText
    ld de, BG_MAP_ALT + HOW_TO_PUZZLE_NUMBERS_Y * BG_MAP_WIDTH + HOW_TO_TEXT_X
    call DrawText
    ld hl, HowToPuzzleNoGuessText
    ld de, BG_MAP_ALT + HOW_TO_PUZZLE_NO_GUESS_Y * BG_MAP_WIDTH + HOW_TO_TEXT_X
    call DrawText
    ld hl, HowToRuleText
    ld de, BG_MAP_ALT + HOW_TO_RULE_Y * BG_MAP_WIDTH + HOW_TO_TEXT_X
    call DrawText
    ld hl, HowToAroundText
    ld de, BG_MAP_ALT + HOW_TO_AROUND_Y * BG_MAP_WIDTH + HOW_TO_TEXT_X
    call DrawText
    ld hl, HowToMineText
    ld de, BG_MAP_ALT + HOW_TO_MINE_Y * BG_MAP_WIDTH + HOW_TO_TEXT_X
    call DrawText
    ld hl, HowToMoveText
    ld de, BG_MAP_ALT + HOW_TO_MOVE_Y * BG_MAP_WIDTH + HOW_TO_TEXT_X
    call DrawText
    ld hl, HowToOpenText
    ld de, BG_MAP_ALT + HOW_TO_OPEN_Y * BG_MAP_WIDTH + HOW_TO_TEXT_X
    call DrawText
    ld hl, HowToFlagText
    ld de, BG_MAP_ALT + HOW_TO_FLAG_Y * BG_MAP_WIDTH + HOW_TO_TEXT_X
    call DrawText
    ld hl, HowToStartText
    ld de, BG_MAP_ALT + HOW_TO_START_Y * BG_MAP_WIDTH + HOW_TO_TEXT_X
    call DrawText
    ld hl, HowToBackText
    ld de, BG_MAP_ALT + HOW_TO_BACK_Y * BG_MAP_WIDTH + HOW_TO_TEXT_X
    jp DrawText

ClearBGMapAlt:
    ld hl, BG_MAP_ALT
    ld bc, BG_MAP_WIDTH * BG_MAP_HEIGHT
    ld a, TILE_BLANK
.loop:
    ld [hli], a
    dec bc
    ld d, a
    ld a, b
    or c
    ld a, d
    jr nz, .loop
    ret

DrawDifficultySelectScreen:
    ld hl, SelectLevelText
    ld de, BG_MAP + DIFFICULTY_TITLE_Y * BG_MAP_WIDTH + DIFFICULTY_TITLE_X
    call DrawText

    ld hl, EasyText
    ld de, BG_MAP + DIFFICULTY_EASY_Y * BG_MAP_WIDTH + DIFFICULTY_ITEM_X
    call DrawText

    ld hl, NormalText
    ld de, BG_MAP + DIFFICULTY_NORMAL_Y * BG_MAP_WIDTH + DIFFICULTY_ITEM_X
    call DrawText

    ld hl, HardText
    ld de, BG_MAP + DIFFICULTY_HARD_Y * BG_MAP_WIDTH + DIFFICULTY_ITEM_X
    call DrawText

    ld hl, BG_MAP + DIFFICULTY_EASY_Y * BG_MAP_WIDTH + DIFFICULTY_CURSOR_X
    ld a, TILE_BLACK_RIGHT_TRIANGLE
    ld [hl], a
    ret

DrawDifficultySelectScreenAlt:
    ld hl, SelectLevelText
    ld de, BG_MAP_ALT + DIFFICULTY_TITLE_Y * BG_MAP_WIDTH + DIFFICULTY_TITLE_X
    call DrawText
    ld hl, EasyText
    ld de, BG_MAP_ALT + DIFFICULTY_EASY_Y * BG_MAP_WIDTH + DIFFICULTY_ITEM_X
    call DrawText
    ld hl, NormalText
    ld de, BG_MAP_ALT + DIFFICULTY_NORMAL_Y * BG_MAP_WIDTH + DIFFICULTY_ITEM_X
    call DrawText
    ld hl, HardText
    ld de, BG_MAP_ALT + DIFFICULTY_HARD_Y * BG_MAP_WIDTH + DIFFICULTY_ITEM_X
    call DrawText
    ld hl, BG_MAP_ALT + DIFFICULTY_EASY_Y * BG_MAP_WIDTH + DIFFICULTY_CURSOR_X
    ld a, TILE_BLACK_RIGHT_TRIANGLE
    ld [hl], a
    ret

DrawTitleLogo:
    ld hl, TitleMap
    ld de, BG_MAP + TITLE_LOGO_BG_Y * BG_MAP_WIDTH + TITLE_LOGO_BG_X
    ld b, TITLE_LOGO_HEIGHT
.row:
    ld c, TITLE_LOGO_WIDTH
.column:
    ld a, [hli]
    add TILE_TITLE_BASE
    ld [de], a
    inc de
    dec c
    jr nz, .column
    ld a, e
    add BG_MAP_WIDTH - TITLE_LOGO_WIDTH
    ld e, a
    jr nc, .nextRow
    inc d
.nextRow:
    dec b
    jr nz, .row
    ret

DrawTitleLogoRows:
.row:
    ld c, TITLE_LOGO_WIDTH
.column:
    ld a, [hli]
    add TILE_TITLE_BASE
    ld [de], a
    inc de
    dec c
    jr nz, .column
    ld a, e
    add BG_MAP_WIDTH - TITLE_LOGO_WIDTH
    ld e, a
    jr nc, .nextRow
    inc d
.nextRow:
    dec b
    jr nz, .row
    ret

DrawTitleMenu:
    ld hl, RandomModeText
    ld de, BG_MAP + TITLE_MENU_START_Y * BG_MAP_WIDTH + TITLE_MENU_TEXT_X
    call DrawText
    ld hl, PuzzleModeMenuText
    ld de, BG_MAP + TITLE_MENU_PUZZLE_Y * BG_MAP_WIDTH + TITLE_MENU_TEXT_X
    call DrawText
    ld hl, HowToPlayMenuText
    ld de, BG_MAP + TITLE_MENU_HOW_TO_Y * BG_MAP_WIDTH + TITLE_MENU_TEXT_X
    call DrawText
    ld hl, BG_MAP + TITLE_MENU_START_Y * BG_MAP_WIDTH + TITLE_MENU_CURSOR_X
    ld a, [wGameTitleSelection]
    and a
    jr z, .draw
    cp 1
    jr z, .drawPuzzle
    ld hl, BG_MAP + TITLE_MENU_HOW_TO_Y * BG_MAP_WIDTH + TITLE_MENU_CURSOR_X
    jr .draw
.drawPuzzle:
    ld hl, BG_MAP + TITLE_MENU_PUZZLE_Y * BG_MAP_WIDTH + TITLE_MENU_CURSOR_X
.draw:
    ld a, TILE_BLACK_RIGHT_TRIANGLE
    ld [hl], a
    ret

DrawTitleCursorUpdate:
    ld a, [wGamePreviousTitleSelection]
    and a
    jr z, .clearStart
    cp 1
    jr z, .clearPuzzle
    ld hl, BG_MAP + TITLE_MENU_HOW_TO_Y * BG_MAP_WIDTH + TITLE_MENU_CURSOR_X
    jr .clear
.clearPuzzle:
    ld hl, BG_MAP + TITLE_MENU_PUZZLE_Y * BG_MAP_WIDTH + TITLE_MENU_CURSOR_X
    jr .clear
.clearStart:
    ld hl, BG_MAP + TITLE_MENU_START_Y * BG_MAP_WIDTH + TITLE_MENU_CURSOR_X
.clear:
    ld a, TILE_BLANK
    ld [hl], a
    ld a, [wGameTitleSelection]
    and a
    jr z, .drawStart
    cp 1
    jr z, .drawPuzzle
    ld hl, BG_MAP + TITLE_MENU_HOW_TO_Y * BG_MAP_WIDTH + TITLE_MENU_CURSOR_X
    jr .draw
.drawPuzzle:
    ld hl, BG_MAP + TITLE_MENU_PUZZLE_Y * BG_MAP_WIDTH + TITLE_MENU_CURSOR_X
    jr .draw
.drawStart:
    ld hl, BG_MAP + TITLE_MENU_START_Y * BG_MAP_WIDTH + TITLE_MENU_CURSOR_X
.draw:
    ld a, TILE_BLACK_RIGHT_TRIANGLE
    ld [hl], a
    ret

Graphics_DrawPuzzleSelectScreen::
    ; Build the selector in the hidden map.  The existing title remains
    ; visible until the complete selector is ready.
    call ClearBGMapAlt
    ld hl, PuzzleSelectTitleText
    ld de, BG_MAP_ALT + 2 * BG_MAP_WIDTH + 4
    call DrawText
    ld hl, PuzzleNumberText
    ld de, BG_MAP_ALT + 7 * BG_MAP_WIDTH + 7
    call DrawText
    call Graphics_UpdatePuzzleNumber
    ldh a, [rLCDC]
    or LCDCF_BG9C00
    ldh [rLCDC], a
    ret

Graphics_StagePuzzleSelect::
    ld a, [wPuzzleSelectStageRow]
    cp 18
    jr nc, .drawText
    ; Clear exactly one hidden-map row per frame, keeping the old screen
    ; visible until the complete selector is ready.
    ld l, a
    ld h, 0
    rept 5
        add hl, hl
    endr
    ld de, BG_MAP_ALT
    add hl, de
    ld a, TILE_BLANK
    ld c, 20
.clearRow:
    ld [hli], a
    dec c
    jr nz, .clearRow
    ld a, [wPuzzleSelectStageRow]
    inc a
    ld [wPuzzleSelectStageRow], a
    ret
.drawText:
    cp 18
    jr nz, .drawNumber
    ld hl, PuzzleSelectTitleText
    ld de, BG_MAP_ALT + 2 * BG_MAP_WIDTH + 4
    call DrawText
    ld a, 19
    ld [wPuzzleSelectStageRow], a
    ret
.drawNumber:
    cp 19
    jr nz, .helpLine1
    ld hl, PuzzleNumberText
    ld de, BG_MAP_ALT + 7 * BG_MAP_WIDTH + 7
    call DrawText
    call Graphics_UpdatePuzzleNumber
    ld a, 20
    ld [wPuzzleSelectStageRow], a
    ret
.helpLine1:
    cp 20
    jr nz, .helpLine2
    ld hl, PuzzleSelectHelpLine1
    ld de, BG_MAP_ALT + 12 * BG_MAP_WIDTH + 1
    call DrawText
    ld a, 21
    ld [wPuzzleSelectStageRow], a
    ret
.helpLine2:
    cp 21
    jr nz, .helpLine3
    ld hl, PuzzleSelectHelpLine2
    ld de, BG_MAP_ALT + 13 * BG_MAP_WIDTH
    call DrawText
    ld a, 22
    ld [wPuzzleSelectStageRow], a
    ret
.helpLine3:
    cp 22
    jr nz, .finish
    ld hl, PuzzleSelectHelpLine3
    ld de, BG_MAP_ALT + 14 * BG_MAP_WIDTH + 1
    call DrawText
    ldh a, [rLCDC]
    or LCDCF_BG9C00
    ldh [rLCDC], a
    ld a, TITLE_STAGE_DONE
    ld [wPuzzleSelectStageRow], a
    ret
.finish:
    ret

Graphics_UpdatePuzzleNumber::
    ld a, [wPuzzleNumber]
    ld b, a
    ld a, b
    cp 100
    jr nz, .not100
    ld a, TILE_DIGIT_0 + 1
    ld [BG_MAP_ALT + 7 * BG_MAP_WIDTH + 7], a
    ld a, TILE_DIGIT_0
    ld [BG_MAP_ALT + 7 * BG_MAP_WIDTH + 8], a
    ld a, TILE_DIGIT_0
    ld [BG_MAP_ALT + 7 * BG_MAP_WIDTH + 9], a
    jr .numberDone
.not100:
    ld hl, BG_MAP_ALT + 7 * BG_MAP_WIDTH + 7
    ld a, TILE_DIGIT_0
    ld [hli], a
    ld c, 0
    ld a, b
.tens:
    cp 10
    jr c, .ones
    sub 10
    inc c
    jr .tens
.ones:
    push af
    ld a, c
    add TILE_DIGIT_0
    ld [hli], a
    pop af
    add TILE_DIGIT_0
    ld [hl], a
.numberDone:
    ret

Graphics_DrawPuzzleResultGuide::
    ld a, [wGameOver]
    and a
    jr nz, .retry
    ld a, [wPuzzleNumber]
    cp PUZZLE_COUNT
    jr nz, .next
    ld hl, PuzzleResultSelectGuideText
    jr .draw
.retry:
    ld hl, PuzzleResultRetryGuideText
    jr .draw
.next:
    ld hl, PuzzleResultGuideText
.draw:
    ld de, BG_MAP + 16 * BG_MAP_WIDTH + 2
    jp DrawText

DrawCopyrightText:
    ld hl, CopyrightText
    ld de, BG_MAP + TITLE_COPYRIGHT_Y * BG_MAP_WIDTH + TITLE_COPYRIGHT_X
    jp DrawText

DrawText:
    ld a, [hli]
    cp $FF
    ret z
    ld [de], a
    inc de
    jr DrawText

DrawStatusBar:
    ld hl, StatusText
    ld de, BG_MAP + STATUS_BG_Y * BG_MAP_WIDTH + STATUS_BG_X
.loop:
    ld a, [hli]
    cp $FF
    ret z
    ld [de], a
    inc de
    jr .loop

DrawClosedBoard:
    call GetBoardBgAddress
    ld a, [wBoardHeight]
    ld b, a
.row:
    ld a, [wBoardWidth]
    ld c, a
    ld a, TILE_CLOSED
.column:
    ld [hli], a
    dec c
    jr nz, .column
    ld a, [wBoardWidth]
    ld e, a
    ld a, BG_MAP_WIDTH
    sub e
    ld e, a
    ld d, 0
    add hl, de
    dec b
    jr nz, .row
    jp DrawBoardFrame

DrawBoardFrame:
    ; Draw only the three outside tiles. The logical board origin and cells
    ; remain unchanged; all writes stay within the 32x32 BG map.
    call GetBoardBgAddress
    ld bc, BG_MAP_WIDTH + 1
    xor a
    sub c
    ld c, a
    ld a, 0
    sbc a, b
    ld b, a
    add hl, bc
    ld a, TILE_FRAME_TOP_LEFT
    ld [hl], a
    inc hl
    ld a, [wBoardWidth]
    ld b, a
    ld a, TILE_FRAME_TOP
.top:
    ld [hli], a
    dec b
    jr nz, .top

    call GetBoardBgAddress
    dec hl
    ld a, [wBoardHeight]
    ld b, a
    ld a, TILE_FRAME_LEFT
.left:
    ld [hl], a
    ld c, a
    ld a, BG_MAP_WIDTH
    add a, l
    ld l, a
    jr nc, .left_no_carry
    inc h
.left_no_carry:
    ld a, c
    dec b
    jr nz, .left
    ret

GetBoardBgAddress:
    ld hl, BG_MAP
    ld a, [wBoardBgY]
    and a
    jr z, .addX
.addRow:
    ld bc, BG_MAP_WIDTH
    add hl, bc
    dec a
    jr nz, .addRow
.addX:
    ld a, [wBoardBgX]
    ld c, a
    ld b, 0
    add hl, bc
    ret

BoardFrameTiles:
    ; top-left: one right/down corner pixel only
    db $00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$01
    ; top: bottom edge only
    db $00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$FE,$FF
    ; left: right edge only
    db $01,$01,$01,$01,$01,$01,$01,$01,$01,$01,$01,$01,$01,$01,$00,$01

ClearEndMessageRow:
    ld hl, BG_MAP + 14 * BG_MAP_WIDTH
    ld b, 20
    ld a, TILE_BLANK
.loop:
    ld [hli], a
    dec b
    jr nz, .loop
    ret

ClearTitleScreenAreas::
    call ClearTitleLogoArea
    call ClearPressStartRow
    jp ClearCopyrightRow

ClearTitleLogoArea:
    ld hl, BG_MAP + TITLE_LOGO_BG_Y * BG_MAP_WIDTH + TITLE_LOGO_BG_X
    ld b, TITLE_LOGO_HEIGHT
.row:
    ld c, TITLE_LOGO_WIDTH
    ld a, TILE_BLANK
.column:
    ld [hli], a
    dec c
    jr nz, .column
    ld de, BG_MAP_WIDTH - TITLE_LOGO_WIDTH
    add hl, de
    dec b
    jr nz, .row
    ret

ClearPressStartRow:
    ld hl, BG_MAP + TITLE_PRESS_START_Y * BG_MAP_WIDTH
    jr ClearTitleTextRow

ClearCopyrightRow:
    ld hl, BG_MAP + TITLE_COPYRIGHT_Y * BG_MAP_WIDTH

ClearTitleTextRow:
    ld b, TITLE_TEXT_ROW_WIDTH
    ld a, TILE_BLANK
.loop:
    ld [hli], a
    dec b
    jr nz, .loop
    ret

StatusText:
    db TILE_LETTER_A + 'M' - 'A', TILE_LETTER_A + 'I' - 'A'
    db TILE_LETTER_A + 'N' - 'A', TILE_LETTER_A + 'E' - 'A'
    db TILE_COLON, TILE_DIGIT_0 + 0, TILE_DIGIT_0 + 0, TILE_DIGIT_0 + 0
    db TILE_BLANK
    db TILE_LETTER_A + 'T' - 'A', TILE_LETTER_A + 'I' - 'A'
    db TILE_LETTER_A + 'M' - 'A', TILE_LETTER_A + 'E' - 'A'
    db TILE_COLON, TILE_DIGIT_0 + 0, TILE_DIGIT_0 + 0, TILE_DIGIT_0 + 0, $FF

RandomModeText:
    db TILE_LETTER_A + 'R' - 'A', TILE_LETTER_A + 'A' - 'A'
    db TILE_LETTER_A + 'N' - 'A', TILE_LETTER_A + 'D' - 'A'
    db TILE_LETTER_A + 'O' - 'A', TILE_LETTER_A + 'M' - 'A'
    db TILE_BLANK, TILE_LETTER_A + 'M' - 'A', TILE_LETTER_A + 'O' - 'A'
    db TILE_LETTER_A + 'D' - 'A', TILE_LETTER_A + 'E' - 'A', $FF

HowToPlayMenuText:
    db TILE_LETTER_A + 'H' - 'A', TILE_LETTER_A + 'O' - 'A'
    db TILE_LETTER_W, TILE_BLANK
    db TILE_LETTER_A + 'T' - 'A', TILE_LETTER_A + 'O' - 'A'
    db TILE_BLANK, TILE_LETTER_A + 'P' - 'A', TILE_LETTER_A + 'L' - 'A'
    db TILE_LETTER_A + 'A' - 'A', TILE_LETTER_Y, $FF

PuzzleModeMenuText:
    db TILE_LETTER_A + 'P' - 'A', TILE_LETTER_U
    db TILE_LETTER_Z, TILE_LETTER_Z
    db TILE_LETTER_A + 'L' - 'A', TILE_LETTER_A + 'E' - 'A'
    db TILE_BLANK, TILE_LETTER_A + 'M' - 'A', TILE_LETTER_A + 'O' - 'A'
    db TILE_LETTER_A + 'D' - 'A', TILE_LETTER_A + 'E' - 'A', $FF

PuzzleSelectTitleText:
    db TILE_LETTER_A + 'P' - 'A', TILE_LETTER_U
    db TILE_LETTER_Z, TILE_LETTER_Z
    db TILE_LETTER_A + 'L' - 'A', TILE_LETTER_A + 'E' - 'A'
    db TILE_BLANK, TILE_LETTER_A + 'S' - 'A', TILE_LETTER_A + 'E' - 'A'
    db TILE_LETTER_A + 'L' - 'A', TILE_LETTER_A + 'E' - 'A', TILE_LETTER_A + 'C' - 'A'
    db TILE_LETTER_A + 'T' - 'A', $FF
PuzzleNumberText:
    db TILE_LETTER_A + 'N' - 'A', TILE_LETTER_A + 'O' - 'A'
    db TILE_BLANK, $FF
PuzzleSelectHelpLine1:
    db TILE_LETTER_U, TILE_LETTER_A + 'P' - 'A', TILE_BLANK
    db TILE_LETTER_A + 'D' - 'A', TILE_LETTER_A + 'O' - 'A', TILE_LETTER_A + 'W' - 'A', TILE_LETTER_A + 'N' - 'A'
    db TILE_COLON, TILE_BLANK, TILE_DIGIT_0 + 1, TILE_BLANK
    db TILE_LETTER_A + 'S' - 'A', TILE_LETTER_A + 'T' - 'A', TILE_LETTER_A + 'E' - 'A', TILE_LETTER_A + 'P' - 'A', $FF
PuzzleSelectHelpLine2:
    db TILE_LETTER_A + 'L' - 'A', TILE_LETTER_A + 'E' - 'A', TILE_LETTER_A + 'F' - 'A', TILE_LETTER_A + 'T' - 'A', TILE_BLANK
    db TILE_LETTER_A + 'R' - 'A', TILE_LETTER_A + 'I' - 'A', TILE_LETTER_A + 'G' - 'A', TILE_LETTER_A + 'H' - 'A', TILE_LETTER_A + 'T' - 'A'
    db TILE_COLON, TILE_BLANK, TILE_DIGIT_0 + 1, TILE_DIGIT_0, TILE_BLANK
    db TILE_LETTER_A + 'S' - 'A', TILE_LETTER_A + 'T' - 'A', TILE_LETTER_A + 'E' - 'A', TILE_LETTER_A + 'P' - 'A', TILE_LETTER_A + 'S' - 'A', $FF
PuzzleSelectHelpLine3:
    db TILE_LETTER_A + 'A' - 'A', TILE_COLON, TILE_BLANK, TILE_LETTER_A + 'S' - 'A', TILE_LETTER_A + 'T' - 'A', TILE_LETTER_A + 'A' - 'A', TILE_LETTER_A + 'R' - 'A', TILE_LETTER_A + 'T' - 'A'
    db TILE_BLANK, TILE_LETTER_A + 'B' - 'A', TILE_COLON, TILE_BLANK, TILE_LETTER_A + 'B' - 'A', TILE_LETTER_A + 'A' - 'A', TILE_LETTER_A + 'C' - 'A', TILE_LETTER_A + 'K' - 'A', $FF
PuzzleResultGuideText:
    db TILE_LETTER_A + 'A' - 'A', TILE_BLANK, TILE_LETTER_A + 'N' - 'A'
    db TILE_LETTER_A + 'E' - 'A', TILE_LETTER_X, TILE_LETTER_A + 'T' - 'A'
    db TILE_BLANK, TILE_LETTER_A + 'B' - 'A', TILE_BLANK
    db TILE_LETTER_A + 'S' - 'A', TILE_LETTER_A + 'E' - 'A', TILE_LETTER_A + 'L' - 'A'
    db TILE_LETTER_A + 'E' - 'A', TILE_LETTER_A + 'C' - 'A', TILE_LETTER_A + 'T' - 'A', $FF
PuzzleResultRetryGuideText:
    db TILE_LETTER_A + 'A' - 'A', TILE_BLANK, TILE_LETTER_A + 'R' - 'A'
    db TILE_LETTER_A + 'E' - 'A', TILE_LETTER_A + 'T' - 'A', TILE_LETTER_A + 'R' - 'A'
    db TILE_LETTER_Y, TILE_BLANK, TILE_LETTER_A + 'B' - 'A'
    db TILE_BLANK, TILE_LETTER_A + 'S' - 'A', TILE_LETTER_A + 'E' - 'A'
    db TILE_LETTER_A + 'L' - 'A', TILE_LETTER_A + 'E' - 'A', TILE_LETTER_A + 'C' - 'A'
    db TILE_LETTER_A + 'T' - 'A', $FF
PuzzleResultSelectGuideText:
    db TILE_LETTER_A + 'A' - 'A', TILE_BLANK, TILE_LETTER_A + 'S' - 'A'
    db TILE_LETTER_A + 'E' - 'A', TILE_LETTER_A + 'L' - 'A', TILE_LETTER_A + 'E' - 'A'
    db TILE_LETTER_A + 'C' - 'A', TILE_LETTER_A + 'T' - 'A', TILE_BLANK
    db TILE_LETTER_A + 'B' - 'A', TILE_BLANK, TILE_LETTER_A + 'S' - 'A'
    db TILE_LETTER_A + 'E' - 'A', TILE_LETTER_A + 'L' - 'A', TILE_LETTER_A + 'E' - 'A'
    db TILE_LETTER_A + 'C' - 'A', TILE_LETTER_A + 'T' - 'A', $FF

INCLUDE "obj/help_text.inc"

HowToPlayTitleText:
    db TILE_LETTER_A + 'H' - 'A', TILE_LETTER_A + 'O' - 'A'
    db TILE_LETTER_W, TILE_BLANK, TILE_LETTER_A + 'T' - 'A'
    db TILE_LETTER_A + 'O' - 'A', TILE_BLANK, TILE_LETTER_A + 'P' - 'A'
    db TILE_LETTER_A + 'L' - 'A', TILE_LETTER_A + 'A' - 'A'
    db TILE_LETTER_Y, $FF
HowToRandomText:
    db TILE_LETTER_A + 'R' - 'A', TILE_LETTER_A + 'A' - 'A'
    db TILE_LETTER_A + 'N' - 'A', TILE_LETTER_A + 'D' - 'A'
    db TILE_LETTER_A + 'O' - 'A', TILE_LETTER_A + 'M' - 'A', TILE_BLANK
    db TILE_LETTER_A + 'M' - 'A', TILE_LETTER_A + 'O' - 'A'
    db TILE_LETTER_A + 'D' - 'A', TILE_LETTER_A + 'E' - 'A', $FF
HowToRandomDetailText:
    db TILE_LETTER_A + 'C' - 'A', TILE_LETTER_A + 'H' - 'A'
    db TILE_LETTER_A + 'O' - 'A', TILE_LETTER_A + 'O' - 'A', TILE_LETTER_A + 'S' - 'A'
    db TILE_LETTER_A + 'E' - 'A', TILE_BLANK, TILE_LETTER_A + 'D' - 'A'
    db TILE_LETTER_A + 'I' - 'A'
    db TILE_LETTER_A + 'F' - 'A', TILE_LETTER_A + 'F' - 'A', TILE_LETTER_A + 'I' - 'A'
    db TILE_LETTER_A + 'C' - 'A', TILE_LETTER_A + 'U' - 'A', TILE_LETTER_A + 'L' - 'A'
    db TILE_LETTER_A + 'T' - 'A', TILE_LETTER_A + 'Y' - 'A', $FF
HowToRandomBoardText:
    db TILE_LETTER_A + 'N' - 'A', TILE_LETTER_A + 'E' - 'A'
    db TILE_LETTER_A + 'W' - 'A', TILE_BLANK, TILE_LETTER_A + 'B' - 'A'
    db TILE_LETTER_A + 'O' - 'A', TILE_LETTER_A + 'A' - 'A', TILE_LETTER_A + 'R' - 'A'
    db TILE_LETTER_A + 'D' - 'A', TILE_BLANK, TILE_LETTER_A + 'E' - 'A'
    db TILE_LETTER_A + 'A' - 'A', TILE_LETTER_A + 'C' - 'A', TILE_LETTER_A + 'H' - 'A'
    db TILE_BLANK, TILE_LETTER_A + 'G' - 'A', TILE_LETTER_A + 'A' - 'A'
    db TILE_LETTER_A + 'M' - 'A', TILE_LETTER_A + 'E' - 'A', $FF
HowToPuzzleText:
    db TILE_LETTER_A + 'P' - 'A', TILE_LETTER_U, TILE_LETTER_Z, TILE_LETTER_Z
    db TILE_LETTER_A + 'L' - 'A', TILE_LETTER_A + 'E' - 'A', TILE_BLANK
    db TILE_LETTER_A + 'M' - 'A', TILE_LETTER_A + 'O' - 'A'
    db TILE_LETTER_A + 'D' - 'A', TILE_LETTER_A + 'E' - 'A', $FF
HowToPuzzleSelectText:
    db TILE_LETTER_A + 'C' - 'A', TILE_LETTER_A + 'H' - 'A', TILE_LETTER_A + 'O' - 'A'
    db TILE_LETTER_A + 'O' - 'A', TILE_LETTER_A + 'S' - 'A', TILE_BLANK
    db TILE_LETTER_A + 'A' - 'A', TILE_BLANK, TILE_LETTER_A + 'N' - 'A'
    db TILE_LETTER_U, TILE_LETTER_A + 'M' - 'A', TILE_LETTER_A + 'B' - 'A'
    db TILE_LETTER_A + 'E' - 'A', TILE_LETTER_A + 'R' - 'A', $FF
HowToPuzzleNumbersText:
    db TILE_LETTER_A + 'U' - 'A', TILE_LETTER_A + 'S' - 'A', TILE_LETTER_A + 'E' - 'A'
    db TILE_BLANK, TILE_LETTER_A + 'T' - 'A', TILE_LETTER_A + 'H' - 'A'
    db TILE_LETTER_A + 'E' - 'A', TILE_BLANK, TILE_LETTER_A + 'N' - 'A'
    db TILE_LETTER_U, TILE_LETTER_A + 'M' - 'A', TILE_LETTER_A + 'B' - 'A'
    db TILE_LETTER_A + 'E' - 'A', TILE_LETTER_A + 'R' - 'A', TILE_LETTER_A + 'S' - 'A', $FF
HowToPuzzleSameText:
    db TILE_LETTER_A + 'S' - 'A', TILE_LETTER_A + 'A' - 'A', TILE_LETTER_A + 'M' - 'A'
    db TILE_LETTER_A + 'E' - 'A', TILE_BLANK, TILE_LETTER_A + 'B' - 'A'
    db TILE_LETTER_A + 'O' - 'A', TILE_LETTER_A + 'A' - 'A', TILE_LETTER_A + 'R' - 'A'
    db TILE_LETTER_A + 'D' - 'A', TILE_BLANK, TILE_LETTER_A + 'A' - 'A'
    db TILE_LETTER_A + 'L' - 'A', TILE_LETTER_A + 'W' - 'A', TILE_LETTER_A + 'A' - 'A'
    db TILE_LETTER_A + 'Y' - 'A', TILE_LETTER_A + 'S' - 'A', $FF
HowToPuzzleNoGuessText:
    db TILE_LETTER_A + 'N' - 'A', TILE_LETTER_A + 'O' - 'A', TILE_BLANK
    db TILE_LETTER_A + 'G' - 'A', TILE_LETTER_U, TILE_LETTER_A + 'E' - 'A'
    db TILE_LETTER_A + 'S' - 'A', TILE_LETTER_A + 'S' - 'A', TILE_LETTER_A + 'I' - 'A'
    db TILE_LETTER_A + 'N' - 'A', TILE_LETTER_A + 'G' - 'A', TILE_BLANK
    db TILE_LETTER_A + 'N' - 'A', TILE_LETTER_A + 'E' - 'A', TILE_LETTER_A + 'E' - 'A'
    db TILE_LETTER_A + 'D' - 'A', TILE_LETTER_A + 'E' - 'A', TILE_LETTER_A + 'D' - 'A', $FF
HowToRuleText:
    db TILE_LETTER_A + 'O' - 'A', TILE_LETTER_A + 'P' - 'A'
    db TILE_LETTER_A + 'E' - 'A', TILE_LETTER_A + 'N' - 'A', TILE_BLANK
    db TILE_LETTER_A + 'A' - 'A', TILE_LETTER_A + 'L' - 'A', TILE_LETTER_A + 'L' - 'A'
    db TILE_BLANK, TILE_LETTER_A + 'S' - 'A', TILE_LETTER_A + 'A' - 'A'
    db TILE_LETTER_A + 'F' - 'A', TILE_LETTER_A + 'E' - 'A', TILE_BLANK
    db TILE_LETTER_A + 'C' - 'A', TILE_LETTER_A + 'E' - 'A', TILE_LETTER_A + 'L' - 'A'
    db TILE_LETTER_A + 'L' - 'A', TILE_LETTER_A + 'S' - 'A', $FF
HowToNumberText:
    db TILE_LETTER_A + 'N' - 'A', TILE_LETTER_U
    db TILE_LETTER_A + 'M' - 'A', TILE_LETTER_A + 'B' - 'A', TILE_LETTER_A + 'E' - 'A'
    db TILE_LETTER_A + 'R' - 'A', TILE_LETTER_A + 'S' - 'A', TILE_BLANK
    db TILE_LETTER_A + 'S' - 'A', TILE_LETTER_A + 'H' - 'A', TILE_LETTER_A + 'O' - 'A'
    db TILE_LETTER_W, TILE_BLANK, TILE_LETTER_A + 'M' - 'A'
    db TILE_LETTER_A + 'I' - 'A', TILE_LETTER_A + 'N' - 'A', TILE_LETTER_A + 'E' - 'A'
    db TILE_LETTER_A + 'S' - 'A', $FF
HowToAroundText:
    db TILE_LETTER_A + 'A' - 'A', TILE_LETTER_A + 'R' - 'A'
    db TILE_LETTER_A + 'O' - 'A', TILE_LETTER_U, TILE_LETTER_A + 'N' - 'A'
    db TILE_LETTER_A + 'D' - 'A', TILE_BLANK, TILE_DIGIT_0 + 8, TILE_BLANK
    db TILE_LETTER_A + 'C' - 'A', TILE_LETTER_A + 'E' - 'A', TILE_LETTER_A + 'L' - 'A'
    db TILE_LETTER_A + 'L' - 'A', TILE_LETTER_A + 'S' - 'A', $FF
HowToMineText:
    db TILE_LETTER_A + 'O' - 'A', TILE_LETTER_A + 'P' - 'A'
    db TILE_LETTER_A + 'E' - 'A', TILE_LETTER_A + 'N' - 'A', TILE_BLANK
    db TILE_LETTER_A + 'M' - 'A', TILE_LETTER_A + 'I' - 'A'
    db TILE_LETTER_A + 'N' - 'A', TILE_LETTER_A + 'E' - 'A', TILE_BLANK
    db TILE_LETTER_A + 'L' - 'A', TILE_LETTER_A + 'O' - 'A'
    db TILE_LETTER_A + 'S' - 'A', TILE_LETTER_A + 'E' - 'A', $FF
HowToOpenText:
    db TILE_LETTER_A + 'A' - 'A', TILE_BLANK
    db TILE_LETTER_A + 'O' - 'A', TILE_LETTER_A + 'P' - 'A'
    db TILE_LETTER_A + 'E' - 'A', TILE_LETTER_A + 'N' - 'A', $FF
HowToMoveText:
    db TILE_LETTER_A + 'A' - 'A', TILE_LETTER_A + 'R' - 'A'
    db TILE_LETTER_A + 'R' - 'A', TILE_LETTER_A + 'O' - 'A'
    db TILE_LETTER_W, TILE_LETTER_A + 'S' - 'A', TILE_BLANK
    db TILE_LETTER_A + 'M' - 'A', TILE_LETTER_A + 'O' - 'A'
    db TILE_LETTER_V, TILE_LETTER_A + 'E' - 'A', $FF
HowToFlagText:
    db TILE_LETTER_A + 'B' - 'A', TILE_BLANK
    db TILE_LETTER_A + 'F' - 'A', TILE_LETTER_A + 'L' - 'A'
    db TILE_LETTER_A + 'A' - 'A', TILE_LETTER_A + 'G' - 'A', TILE_BLANK
    db TILE_LETTER_U, TILE_LETTER_A + 'N' - 'A'
    db TILE_LETTER_A + 'F' - 'A', TILE_LETTER_A + 'L' - 'A'
    db TILE_LETTER_A + 'A' - 'A', TILE_LETTER_A + 'G' - 'A', $FF
HowToStartText:
    db TILE_LETTER_A + 'S' - 'A', TILE_LETTER_A + 'T' - 'A'
    db TILE_LETTER_A + 'A' - 'A', TILE_LETTER_A + 'R' - 'A'
    db TILE_LETTER_A + 'T' - 'A', TILE_BLANK, TILE_LETTER_A + 'P' - 'A'
    db TILE_LETTER_A + 'A' - 'A', TILE_LETTER_U
    db TILE_LETTER_A + 'S' - 'A', TILE_LETTER_A + 'E' - 'A', $FF
HowToBackText:
    db TILE_LETTER_A + 'B' - 'A', TILE_BLANK
    db TILE_LETTER_A + 'R' - 'A', TILE_LETTER_A + 'E' - 'A'
    db TILE_LETTER_A + 'T' - 'A', TILE_LETTER_U
    db TILE_LETTER_A + 'R' - 'A', TILE_LETTER_A + 'N' - 'A', TILE_BLANK
    db TILE_LETTER_A + 'T' - 'A', TILE_LETTER_A + 'I' - 'A'
    db TILE_LETTER_A + 'T' - 'A', TILE_LETTER_A + 'L' - 'A'
    db TILE_LETTER_A + 'E' - 'A', $FF

SelectLevelText:
    db TILE_LETTER_A + 'S' - 'A', TILE_LETTER_A + 'E' - 'A'
    db TILE_LETTER_A + 'L' - 'A', TILE_LETTER_A + 'E' - 'A'
    db TILE_LETTER_A + 'C' - 'A', TILE_LETTER_A + 'T' - 'A'
    db TILE_BLANK
    db TILE_LETTER_A + 'L' - 'A', TILE_LETTER_A + 'E' - 'A'
    db TILE_LETTER_V, TILE_LETTER_A + 'E' - 'A'
    db TILE_LETTER_A + 'L' - 'A', $FF

EasyText:
    db TILE_LETTER_A + 'E' - 'A', TILE_LETTER_A + 'A' - 'A'
    db TILE_LETTER_A + 'S' - 'A', TILE_LETTER_Y, $FF

NormalText:
    db TILE_LETTER_A + 'N' - 'A', TILE_LETTER_A + 'O' - 'A'
    db TILE_LETTER_A + 'R' - 'A', TILE_LETTER_A + 'M' - 'A'
    db TILE_LETTER_A + 'A' - 'A', TILE_LETTER_A + 'L' - 'A', $FF

HardText:
    db TILE_LETTER_A + 'H' - 'A', TILE_LETTER_A + 'A' - 'A'
    db TILE_LETTER_A + 'R' - 'A', TILE_LETTER_A + 'D' - 'A', $FF

CopyrightText:
    db TILE_COPYRIGHT
    db TILE_DIGIT_0 + 2, TILE_DIGIT_0 + 0, TILE_DIGIT_0 + 2, TILE_DIGIT_0 + 6
    db TILE_BLANK
    db TILE_LETTER_A + 'A' - 'A', TILE_LETTER_A + 'K' - 'A'
    db TILE_LETTER_A + 'I' - 'A', TILE_LETTER_A + 'H' - 'A'
    db TILE_LETTER_A + 'I' - 'A', TILE_LETTER_A + 'R' - 'A'
    db TILE_LETTER_A + 'O' - 'A', TILE_BLANK
    db TILE_LETTER_A + 'S' - 'A', TILE_LETTER_A + 'E' - 'A'
    db TILE_LETTER_A + 'K' - 'A', TILE_LETTER_A + 'I' - 'A'
    db TILE_LETTER_A + 'N' - 'A', TILE_LETTER_A + 'E' - 'A', $FF

SECTION "Graphics Data", ROM0

Tiles:
    INCBIN "obj/tiles.2bpp"
TilesEnd:

FontTiles:
    INCBIN "obj/font.2bpp"

HelpFontTiles:
    INCBIN "obj/help_font.2bpp"

CursorTiles:
    INCBIN "obj/cursor.2bpp"

TitleTiles:
    INCBIN "obj/title_tiles.2bpp"
TitleTilesEnd:
ASSERT TitleTilesEnd - TitleTiles >= TITLE_TILE_COUNT * TILE_BYTES

TitleMap:
    INCBIN "obj/title_map.bin"
