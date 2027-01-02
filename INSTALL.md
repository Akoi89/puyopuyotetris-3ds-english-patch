# Install guide

The [README](README.md#installation) has the main steps. This page covers them in more detail, along with the Japanese-voice edition, the Luma folder, patching your own DLC and troubleshooting.

- [Getting the right dump](#getting-the-right-dump)
- [Getting the original back](#getting-the-original-back)
- [Patching the game](#patching-the-game)
- [Installing](#installing)
- [Making the DLC yourself](#making-the-dlc-yourself)
- [Japanese voices](#japanese-voices)
- [Luma folder](#luma-folder)
- [More fixes](#more-fixes)

## Getting the right dump

The patch turns a **decrypted `.cci`** of the Japanese game into the patched `.cia`. It's strict about the source, and a file of the right size isn't necessarily the right file.

- Hold Start while you turn on the 3DS to open GodMode9, picking it from the menu if one comes up. Press HOME, choose Title manager and the SD card, press A on the game itself (`0004000000101200`, not its update or DLC), then Manage Title, then **Build CIA (legit)**. The `.cia` ends up in `gm9/out` on the SD card.
- Don't pick **Build CIA (standard)**. That one decrypts while it builds.
- Don't decrypt or trim the file in GodMode9. You'd get a file of the right size with different bytes, and running the PC decryptor on it afterwards doesn't fix it.
- Don't dump while the English version is installed. GodMode9 would dump that one. See [Getting the original back](#getting-the-original-back).

Then decrypt it on the PC:

1. Check the size of the dumped `.cia` (right click, Properties, the Size line). It should be **475,202,624 bytes**. If it's different, dump it again before you spend time decrypting.
2. Get [Batch CIA 3DS Decryptor](https://gbatemp.net/download/batch-cia-3ds-decryptor.35098/) and extract it to a new folder.
3. Put the `.cia` in that folder and run `Batch CIA 3DS Decryptor.bat`.
4. It writes `<your file name>-decrypted.cci` next to it, **475,189,248 bytes**. Don't rebuild, trim or re-pack it. Keep it, because every later update needs it.

Your `.cci` won't have the same hash as mine, and that's fine. The decryptor writes a few random bytes into the file header, and the patch ignores them. Everything else has to match. Check the hash of the patched `.cia` at the end instead.

This is only for the game. [The DLC is prepared differently](#making-the-dlc-yourself).

## Getting the original back

If you're updating and no longer have the original `.cci`, back up your save with Checkpoint or JKSM, delete the patched game, download the Japanese one again from the eShop, and dump that. This only works if you bought it there. Restore your save after you've installed the new patched `.cia`.

## Patching the game

You need the decrypted `.cci` and `PuyoPuyoTetris-Base-xdelta.zip` from the [release page](https://github.com/Akoi89/puyopuyotetris-3ds-english-patch/releases/latest). The zip has the patch and `xdelta3.exe` in it. `PuyoPuyoTetris-xdelta-patches-1.1.10.zip` works too: it holds the same patch plus the one for the DLC.

1. Extract the zip to a new folder on your PC, copy the `.cci` into it and rename the copy to `game.cci`. If Windows hides file extensions, type only `game`.
2. Open the folder in File Explorer, click the address bar, type `cmd.exe` and press Enter. This opens a Command Prompt window. Use that one, not PowerShell.
3. Run this:

   ```bat
   xdelta3.exe -d -s game.cci PuyoPuyoTetris-EN-voices-1.1.10.xdelta PuyoPuyoTetris-EN-voices-1.1.10.cia
   ```

   It prints nothing when it works, so wait until the prompt comes back. If the source is wrong, it stops with an error.

4. Check the result:

   ```bat
   certutil -hashfile PuyoPuyoTetris-EN-voices-1.1.10.cia SHA256
   ```

   It has to be this one, and the file has to be 514,511,936 bytes:

   ```
   041d76cd84a009d89a7036ffc9ab260e5389e3148a03112b6c52e649cafc8653
   ```

If it isn't, don't install the file. See [More fixes](#more-fixes).

## Installing

The order matters:

1. **The patched game.** It replaces the Japanese one, so don't delete that first. Your save carries over.
2. **Sega's v1.2.0 update,** the Japanese one, as it is. If you already have it, there's nothing to do.
3. **The DLC,** `PuyoPuyoTetris-DLC-patched.cia` or the one you made. It's optional, and the game runs without it. If an older version is installed, install this one over it.

Use FBI for the DLC. The standard Custom Install can't install it and lists it as Failed. The file isn't damaged: it leaves out the empty parts of Sega's DLC, which is why the game starts faster with it, and Custom Install doesn't make all the folders the remaining parts need. [Version 2.1-fork4 of my fork](https://github.com/Akoi89/custom-install/releases/tag/v2.1-fork4) or later installs it.

The title screen should say **ENG 1.1.10**. The console lists the game as version 1.1.10 and the DLC as 0.3.4.

If you have a file called `PuyoPuyoTetris-Update-patched.cia`, don't use it. It was up for a few hours in September 2026 and did nothing, because the game never reads its files from an update. Uninstall it and put Sega's update back.

## Making the DLC yourself

`PuyoPuyoTetris-DLC-patched.cia` on the release page is ready to install, so you can skip this. If you'd rather make the same file from your own DLC dump, you need `PuyoPuyoTetris-DLC-xdelta.zip` and a copy of `ctrtool.exe`, which comes with Batch CIA 3DS Decryptor.

**Don't run the decryptor itself on the DLC.** It doesn't finish a DLC with this many parts.

1. Dump the DLC, title ID `0004008C00101200`, the same way as the game, with **Build CIA (legit)**. Mine is 115,326,016 bytes. Do it before you install the English DLC, because GodMode9 dumps whichever one is installed.
2. Extract the zip to a new folder on your PC. Put the dump and `ctrtool.exe` in it, and rename the dump to `dlc.cia`. If Windows hides file extensions, type only `dlc`.
3. Open a Command Prompt there, as in [Patching the game](#patching-the-game), and run these one at a time:

   ```bat
   mkdir parts
   ctrtool.exe --contents=parts\content dlc.cia
   copy /b parts\content.* dlc-joined.bin
   certutil -hashfile dlc-joined.bin SHA256
   ```

   The second one takes the 701 parts out of the dump and prints thousands of lines, which is normal. The third joins them into one file, and the last prints its hash.

4. The hash has to be this one, and the file has to be 115,277,824 bytes:

   ```
   54c770a5219f513500c7565b4fa277d39e0a9294899949d3c3a6d78937bf2af8
   ```

5. Then apply the patch, which prints nothing when it works, and check the result.

   ```bat
   xdelta3.exe -d -s dlc-joined.bin PuyoPuyoTetris-DLC-0.3.4.xdelta PuyoPuyoTetris-DLC-patched.cia
   certutil -hashfile PuyoPuyoTetris-DLC-patched.cia SHA256
   ```

You should get the same file as the ready-made DLC, 98,583,424 bytes. Its hash is in [the list in the README](README.md#files). After that you can delete the `parts` folder and `dlc-joined.bin`.

If the `parts` folder has fewer than 701 files, your console only has part of the DLC, so use the ready-made one. If the hash in step 4 is wrong, delete `parts` and `dlc-joined.bin` and try again, and if it's still wrong, dump the DLC again.

Don't use a DLC patch file from before 0.3.4 with these steps. Those couldn't work by following their readme, which was my mistake. An encrypted dump you already have is fine.

## Japanese voices

This edition has the same English text and graphics, with every voice left in Japanese. The current version hasn't been run on a console yet. It has the same title ID and the same version on the title screen as the English-voice one, so install one or the other. To tell them apart, listen to the HOME Menu: this edition has Sega's Japanese voice there.

1. Get a decrypted `.cci` of the game, as in [Getting the right dump](#getting-the-right-dump).
2. Download `PuyoPuyoTetris-JP-voices-xdelta-patches-1.1.10.zip` and extract it to a new folder. Copy the `.cci` into it and rename the copy to `game.cci`.
3. Patch the game in a Command Prompt:

   ```bat
   xdelta3.exe -d -s game.cci PuyoPuyoTetris-JP-voices-1.1.10.xdelta PuyoPuyoTetris-JP-voices-1.1.10.cia
   certutil -hashfile PuyoPuyoTetris-JP-voices-1.1.10.cia SHA256
   ```

   The result has to be 490,886,208 bytes with this hash:

   ```
   42ac9772312c29b430a72ec8e31ad9714b0c0c97616a31c6c2b5326031146c7c
   ```

4. [Install](#installing) it in the same order, with `PuyoPuyoTetris-DLC-JP-voices-0.3.4.cia` as the DLC.

To make that DLC yourself, follow [the DLC steps](#making-the-dlc-yourself) in the folder with this zip's files, but use these commands in step 5:

```bat
xdelta3.exe -d -s dlc-joined.bin PuyoPuyoTetris-DLC-JP-voices-0.3.4.xdelta PuyoPuyoTetris-DLC-JP-voices-0.3.4.cia
certutil -hashfile PuyoPuyoTetris-DLC-JP-voices-0.3.4.cia SHA256
```

The result has to be 102,921,088 bytes, with the hash for that file in [the list in the README](README.md#files).

There's also a [Luma folder](#luma-folder) for this edition, `PuyoPuyoTetris-JP-voices-LayeredFS.zip`.

## Luma folder

This method needs no dumping, decrypting or patching. Luma3DS loads the English files from your SD card when the game starts. It only works on top of the Japanese game, and it can't change the logo on the HOME Menu. The current folders haven't been run on a console yet.

1. Have the original Japanese game and Sega's v1.2.0 update installed. If you already installed the patched `.cia`, you don't need this.
2. In Luma3DS, turn on **Enable game patching**: hold Select while the console boots, tick it, and press Start to save.
3. Download `PuyoPuyoTetris-LayeredFS.zip` from the [release page](https://github.com/Akoi89/puyopuyotetris-3ds-english-patch/releases/latest) and extract it. For Japanese voices it's `PuyoPuyoTetris-JP-voices-LayeredFS.zip`.
4. Copy its `luma` folder to the root of your SD card, merging it with the `luma` folder that's already there. **Don't replace that folder.** It holds your other Luma files. You should end up with `luma/titles/0004000000101200/romfs` and a lot of folders inside it.
5. If you want the DLC, install the file for your voices with FBI: `PuyoPuyoTetris-DLC-patched.cia` for English or `PuyoPuyoTetris-DLC-JP-voices-0.3.4.cia` for Japanese. A Luma folder can't change DLC.
6. Start the game. The title screen should say **ENG 1.1.10**.

To update, or to switch between English and Japanese voices, delete the `romfs` folder inside `luma/titles/0004000000101200` first and then copy the new one in. If you only merge them, old files stay behind. To go back to the original game, just delete it. Your saves aren't touched either way.

## More fixes

- **"Target window checksum mismatch":** the source isn't the file the patch was made from. Usually GodMode9 decrypted or trimmed the dump, or it was built with Build CIA (standard), or the English version was installed when you dumped. [Dump it again](#getting-the-right-dump).
- **The output has the right size but the wrong hash:** don't install it. Check that you hashed the new file, and that the zip matches the [hash in the README](README.md#files). If both are right, the source is the problem.
- **The DLC patch is refused:** check the hash of `dlc-joined.bin` first. If you ran the decryptor on the DLC, start again from the encrypted dump.
- **"xdelta3.exe is not recognized":** the window isn't open in the folder that has the files, or you're in PowerShell. Open it from the address bar with `cmd.exe`.
- **The decryptor doesn't produce a `.cci`:** check that you dumped the game itself, title ID `0004000000101200`, and not the update or the DLC.
- **The title screen doesn't say ENG 1.1.10:** check that the install finished. If you installed the patched `.cia`, also rename any `luma/titles/0004000000101200` folder, since its files load over the patched ones.
- **The Luma folder does nothing:** check that Enable game patching is on, and that the folder is spelled exactly `luma/titles/0004000000101200/romfs`.
- **English and Japanese are mixed with the Luma folder:** zips from before 28 October 2026 were missing about 120 files. Download the current one, delete the old `romfs` folder and copy the new one in.
- **The DLC crashes Azahar:** it doesn't work in that emulator. Installing it crashed the one version I tried, and with the files put in by hand the game stopped when I switched to the EX chapters. Sega's own DLC is fine there.
- **The game takes over a minute to start:** that's Sega's full DLC, or an English one from before 0.3.3. The current one leaves out the empty parts.

If none of this helps, post in [issue 1](https://github.com/Akoi89/puyopuyotetris-3ds-english-patch/issues/1) with how you dumped the game and what the error said.
