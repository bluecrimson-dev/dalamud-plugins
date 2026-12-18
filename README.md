# Contextual by Elayna

[Installation guide](https://bluecrimson-dev.github.io/dalamud-plugins/) | [Repository feed](https://bluecrimson-dev.github.io/dalamud-plugins/repo.json)

## Dress for the occasion

Create a context for each example. Set its location and conditions, then link a Glamourer design under **Actions > Glamours** and select it under **On entry**. The design applies when that context becomes the active glamour context, even if the weather or time changes during your visit.

- **Club outfit.** Choose the club's exact address and set **Area** to **Both**. Wear your club outfit as soon as you arrive on the premises.
- **Raincoat outside.** At the same address, set **Area** to **Yard** and choose **Rain** under **Weather & Schedule**. Your raincoat applies only while you are outside in that yard and it is raining.
- **Pajamas at home.** Choose your home address, set **Area** to **Interior** and set **Eorzea hours** to **22:00 to 06:00**. Use **Local hours** instead if you prefer your own bedtime.

Enable each context and turn on context automation in Preferences. You can also filter by character or job.

## Switch between a venue's looks

Link your dance outfit, formalwear and casual look to the club context. Open `/ctx glam` to see only the designs linked to the active glamour context. Click a name to change immediately. Leave **On entry** off for manual selection, or choose **Turn off** to end the override for this visit.

## When contexts overlap

Put **Raincoat** above **Club** using **Up** in the context list. Both match in the rainy yard. The raincoat wins the glamour tie, while the club's furniture profile can stay active. When you go inside or the rain stops, **Club** takes over again. Extra conditions filter matches without raising their priority.

- **Glamours** use one matching context with linked designs. Exact address wins over size and layout, then house size alone. List order breaks ties. The Switcher shows that context's list. Minion effects independently use the first matching exact address with linked effects.
- **Mod profiles** can combine. For the same mod in the same collection, one whole entry wins. Interior takes precedence over Estate, then Ward. Within a timing, location specificity and list order break ties.
- **Stop lower-priority contexts** under **Actions** blocks every lower automatic match, even for actions left empty. Contexts rank by their strongest current match (Interior, Estate, Ward), then location specificity and list order. Keep this off on **Raincoat** if you want **Club** to keep supplying furniture. Manual profiles are independent.

## Load furniture before it appears

As a guest, add the venue's furniture mods under **Library > Mod profiles**. The game needs each mod active before it renders the furniture. Set **Activation timing** separately for each mod.

- **Estate for indoor furniture.** Load the mod at the plot before entering the house. **Interior** can be too late because the room is already loading.
- **Ward for yard furniture.** Load the mod as soon as you enter the ward, before the yard comes into view. This applies throughout the ward.

Link the profile under **Contexts > Actions > Mod profile**. Use the exact estate address and **Area > Both**. Keep the furniture context free of indoor, weather or schedule restrictions that could delay loading. Check Status before entering.

## Optional minion effects for owners

For a skybox at your home or venue, create an effect in **Library > Minion effects** with the correct mod and a supported stationary minion you have unlocked. Link it under **Contexts > Actions > Minion effects**. Use **Position** to save its indoor placement and select it under **On house entry**.

When you enter the house, Contextual enables the mod, summons the minion and places it at the saved position. Open `/ctx vfx` to switch among the effects linked to this venue and available in your current area.

If a venue prohibits minions, leave them dismissed and keep automatic summoning off.

## Chat commands

Use `/ctx` or `/contextual` in game chat. Open `/ctx about` to search these shortcuts.

**Windows and switching**

- `/ctx` Open Contexts.
- `/ctx contexts` Open Contexts.
- `/ctx glam` Toggle the Glamours tab of the Switcher.
- `/ctx glam off` End the glamour override for this visit.
- `/ctx vfx` Toggle the Minion VFX tab of the Switcher.
- `/ctx overview` Open the Status page.
- `/ctx profiles` Open Mod profiles.
- `/ctx utilities` Open Tools and Diagnostics.
- `/ctx settings` Open Preferences.
- `/ctx about` Open About and the command reference.
- `/ctx help` Print a command summary in chat.

**Automation and diagnostics**

- `/ctx on` Enable automation.
- `/ctx off` Disable automation, clear manual profiles and release temporary overrides.
- `/ctx restore` Clear manual profiles and release temporary overrides. Automation can reapply them.
- `/ctx status` Print the location, override status and override count.
- `/ctx log` Open the full diagnostics log.
- `/ctx penumbra` Refresh Penumbra information and print the collection and mod count.

For support, include the version, what you tried and what happened. Remove private names, locations and mod details from any log excerpt before sharing.
