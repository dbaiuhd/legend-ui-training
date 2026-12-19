## In-Game UI Panel References

When the user provides in-game Legend/Mir UI screenshots or empty panel frames, treat them as high-value references for functional interface design rather than marketing key art.

### Approved Circular Panels And Story Quest Art

- For 世界地图选区、龙宫探索/排行、战令矩阵、收藏图鉴、档位礼包对比、宝阁奖池 and 开服活动多子页, read the relevant section of [approved-activity-systems-20261117.md](approved-activity-systems-20261117.md). It adds 38 distinct screenshot references from the user's local directory, with source mapping in the linked manifest. Reuse stable series shells while adapting internal layouts to the actual function.

- For 圆盘养成、八卦、神器、镶嵌、剧情任务图、NPC功能图、专属装备任务、功法或秘境解锁, read [approved-ui-story-20261110.md](approved-ui-story-20261110.md). It records 18 user-approved examples and links their original images.
- Distinguish standard functional windows from illustrated quest/function panels. Standard windows retain the dry black-iron default. Story/function panels may use a themed character, creature, location, calligraphic heading, and localized cyan, green, red, or gold light while keeping actual text, attributes, costs, rewards, and item slots readable.
- Do not force illustrated quest panels into a generic title-bar/left-navigation/bottom-button template, or mistake them for buy-traffic banners because they contain large art and titles. Classify by the task, progression, and interaction content.
- Approval applies to composition and visual language; low-resolution compression, unreadable small text, and uncertain exterior transparency in the examples are not output requirements.
- For 武神养成、专属装备展示、五行礼包、主题特权、元素切换 and 跨服地图宣战, also read the relevant category in [approved-themed-ui-20261117.md](approved-themed-ui-20261117.md). These user-approved themed in-game interfaces may use sculpted dragon silhouettes, strong local gold/red or blue effects, and irregular edges. They are a separate branch from quiet standard lists; keep text and controls readable and follow the current prototype.
- For 怪物图鉴、地图/副本入口、小型合成窗、每日奖励、分档礼包、经典圆盘或角色养成, read the relevant section in [approved-legacy-ui-20261120.md](approved-legacy-ui-20261120.md). It records seven user-attached classic references and their local manifest.
- When the deliverable is a mobile interface, also read [mobile-ui-design.md](mobile-ui-design.md). Keep the learned Legend material and hierarchy, then adapt the layout to touch targets, safe areas, screen ratio, scrolling, and persistent primary actions.

Standard windows: follow the current project first. The examples below are alternatives, not a combined material or component checklist.

- Standard list and utility panels:
  - 标准功能窗口默认使用低饱和、干燥黑铁，常规活动列表、福利列表与商城表格沿用这一默认。手游版可以扩大触控区域、提高选中态对比并设置底部主要操作栏。插画式剧情任务、主题礼包、特权与专属功能按上面的独立分支选择主题场景和局部配色，信息区仍保持清晰可读。
  - 古铜与暗金仅用于少量标题文字、按钮细边、关键数值或极小结构提示，不作为大面积主材质；大面仍由暗石、干燥黑铁和低亮内容床承担。
  - 重度做旧必须遵循“外重内静”：外框、标题条、按钮外壳、铆钉和机械结构可以有明显划痕、氧化、缺口与石化磨损；内容床、文字底和道具格内部保持安静、低噪声、可读。
  - 避免无功能的玻璃拟态、胶囊按钮、满屏渐变和装饰压过功能，也避免黑金假高级和全面脏旧。手游需要清楚的按下、选中、禁用、冷却和可领取状态，龙头、角花、宝石与金边不能侵占真实内容。主题金龙或发光按钮按相关参考选用，不把它们一概当作失败信号。
- Use dark stone, black iron, aged bronze, muted gold, and cold silver as the base material palette.
- For new work, let a low-contrast seam or a change of surface finish the edge. Retain carved frames and corner motifs when specified by the prototype or series. Do not add a continuous bright rim to make a window look finished.
- Good frame references from user: thin layered outer borders in weathered bronze/cold iron, with scratched stone-metal texture, beveled inner rails, and small dragon/claw corner accents that extend outside the rectangle without stealing content space.
- Good material references from user: rough black leather or dark stone content beds, mottled gray-brown metal top bars, tarnished gold highlights only on edges, and controlled ember/red accents reserved for selected states or premium panels.
- Good functional panel references from user: large low-brightness rectangular windows with thin double-line inner dividers, black-brown content surfaces, gray scratched metal headers, and almost no decorative glow except tiny corner gems or status dots.
- Recent good functional references from user include 天地灵宝、五行刷新、技能强化 panels: compact PC-client modals with dark matte content beds, thin aged bronze/iron borders, small square item slots, top title strip, close button, and a clear bottom action button.
- Upgrade/refine panels can use a central emblem or circular mechanism, surrounding equipment/item nodes, directional arrows, and a right-side detail column for selected item, attributes, material cost, success rate, and activation state.
- Follow project state colors. A changed attribute is not necessarily a loss. Compare the old and new values and their gameplay meaning before applying gain or loss colors; keep unchanged values neutral unless specified.
- In four-grid upgrade panels, align equivalent cells and separate each slot from its count. A shadow inside a recess and a narrow lit face on an active button can distinguish their roles without a thick bevel.
- Reward/activity list panels should use calm horizontal rows: dark row strips, clear icon slots, small gold/green/red state text, right-aligned stone-metal claim buttons, and tabs that look embedded into the frame rather than floating.
- Empty crafting/awakening frames can use a heavier industrial fantasy language: gunmetal rails, rivets, red cloth tassels, subtle circular mechanism engraving, gold arrow accents, and deep matte center areas reserved for equipment slots.
- Prefer worn, dry, low-saturation material over glossy luxury: chipped silver edges, oxidized bronze seams, dusty black stone, soot-dark leather, and muted red cloth; avoid bright polished gold, smooth plastic bevels, or modern glassy panels.
- For benefit/shop/pop-up panels, start from a compact functional shell and adapt it to the target mobile orientation: narrow title strip, restrained navigation, calm central reward area, consistent square item slots, touch-sized stone/metal buttons, and a persistent primary action when the content scrolls.
- Highlight the selected tier locally according to the prototype. Payment, selection and availability are different states.
- Keep the center content area calm, dark, and flat enough to hold dense Chinese text, item grids, maps, or reward rows.
- For a read-only heading, start with letterforms on the existing surface. Preserve a specified title plaque or interactive tab; do not give every heading the same raised treatment.
- Reserve bright color for functional emphasis: green for eligible/positive values, red for locked/insufficient states, gold for rewards and primary buttons, blue/cyan for selected tabs or secondary highlights.
- Empty frame assets should preserve transparent exterior edges, clean inner margins, and enough dark negative space for future UI content.

Useful layout patterns from these references:

- Large modal frame: separate the heading and close target from the dark content region; preserve the specified margins and controls.
- Left navigation plus content: vertical tab list on the left, selected tab brighter, right side used for reward rows, maps, synthesis, or detail panels.
- Item grid panel: right-side or central grid with identical square slots, visible gutters, dark slot fill, and subtle bevels.
- Map/detail panel: image or map on the left, explanatory copy on the right, rewards along the bottom, CTA button below the copy.
- Upgrade/refine panel: central emblem or equipment position, surrounding selectable nodes, right-side attribute comparison, bottom primary action button.
- Multi-column class panel: three evenly weighted columns for warrior, mage, and taoist-style progression, each with emblem, stats, and cost rows.
- Activity/reward table: left category tabs, table header row, item icon column, reward/count columns, and repeated claim buttons aligned in one vertical rhythm.

Huaban UI component references:

- Treat Huaban board examples such as btn1_81bfbcc.png as button asset guidance: build full button sets, not isolated decorative plates. A usable mobile Legend button set needs normal, pressed, selected, disabled, insufficient-resource, cooldown, and claimable states with consistent touch size, bevel, shadow, and Chinese label placement.
- Button assets should use stone, aged bronze, dark iron, muted gold trim, and crisp bevels; avoid generic glossy gradients, pill-shaped controls, and oversized bloom. Button text should be short, centered, high-contrast Chinese such as 强化, 刷新, 激活, 领取, 确认, 前往, and 购买, with enough padding for touch.
- Treat frame_chat_02-like references as practical chat/message frame assets, not ornate pop-up windows. Chat frames need dark semi-transparent message beds, compact channel tabs, readable message rows, an input strip, and a small send/action button without covering gameplay.
- Chat/message borders should stay thin and low-contrast so text remains primary; use aged metal corners only as subtle anchors, and preserve enough transparency for in-game overlay use while keeping Chinese messages legible.
- Treat achieve_bg-like references as achievement, codex, quest, or collection panel beds: left category list or top tabs, repeated achievement rows, badge/icon slots, progress text, completed/uncompleted states, and right-aligned reward or claim controls.
- Achievement progress bars should be dark metal tracks with restrained gold/green fill; completed badges can be warmer gold, locked badges should be darker and desaturated, and reward icons must stay aligned to the same grid rhythm.
- Treat bg_win32, bg, bk, and mb references as reusable window background beds: dark stone, soot leather, black iron, or brown-black matte surfaces with thin inner borders, quiet divider lines, and a center content bed calmer than the frame.
- Treat 超变框, common_door1, and named frame assets as reusable nine-slice frame references. Corners may carry dragon claws, metal knots, gems, cloth ties, or carved motifs, but straight edges should remain continuous and stretchable.
- Nine-slice frame assets should preserve transparent exterior pixels, clean inner safe margins, and a rectangular content opening that can hold dense Chinese UI; do not let corner sculptures intrude into tab labels, close buttons, item grids, or primary action areas.
- Avoid generic mobile UI drift: do not turn Legend UI into glassmorphism, soft rounded cards, pastel gradients, or generic anime RPG interfaces. Keep rounded corners small and structural, while allowing mobile-specific touch spacing and fixed bottom actions.
- If a reference feels like a modern mobile activity page, borrow its spacing clarity and touch hierarchy only when useful. Keep the final interface grounded in rough Legend/Mir materials and the current mobile prototype.

Full Huaban UI board learning signals:

- The verified full visible board `传奇游戏UI图` contains 6217 usable pins from board 82051669; use it as a noisy reference index, not as unfiltered training truth. Treat the 3701 unknown or weakly titled items as candidates for visual review only, not prompt rules.
- Strong category signals from the board: button assets, chat/message frames, achievement/codex/quest panels, window background beds, nine-slice frames, activity/reward panels, inventory/item grids, map panels, HUD/full screenshots, and AI-generated materials.
- Button references in the full board often include raw asset sheets, active/claimed/activated states, top-bar dragon-head buttons, and upgrade/forge controls. For Legend UI prompts, ask for complete state families and consistent label placement instead of one-off button ornaments.
- Window/background references frequently use names like bg, bk, mb, newbg, and xianbanbeijing. Interpret these as reusable dark content beds, not finished posters: preserve low-contrast centers, thin dividers, and room for Chinese copy, item grids, and tab columns.
- Nine-slice/frame references include NPC dialogue frames, common_door1, 超变框, sponsor frames, dragon frames, and strip frames. Use them to guide stretchable frame construction: stable straight edges, decorative corners, transparent exterior margins, and a content opening that remains function-first.
- Achievement, codex, quest, and atlas references often appear as texture atlases or panel beds rather than complete screens. Convert them into usable layouts with category tabs, repeated rows, badge slots, progress bars, reward cells, and right-aligned action buttons.
- Inventory/item-grid references include icon sheets, goods icons, 56-128px item assets, and backpack-like collections. Keep item slots square, gutters consistent, icon glow contained inside slots, and row/column rhythm stronger than decoration.
- Activity/reward references may drift toward web event pages or mobile campaigns. Borrow the clear reward hierarchy, state labels, claim-button rhythm, and touch spacing; keep the material language rough, dark, bronze/iron, and appropriate to the current mobile prototype.
- Map references should be treated as functional travel panels: map image or region list, current-location highlight, boss/teleport markers, reward strip, and a compact cost/confirm area. Do not turn map panels into cinematic landscape posters.
- HUD/full-screen references are useful for structure: dense top bars, side icons, quest stacks, chat strips, minimaps, item bars, and modal layering. Extract layout density and interaction hierarchy, but do not copy unrelated web-page or xianxia/mobile visual language.
- AI-generated material references should be used cautiously. They can suggest silhouette, material mood, or fantasy motifs, but should not override functional UI requirements, readable Chinese text, clean grid alignment, or Legend PC-client roughness.
- When using the full board as reference, prefer category-specific rules over generic “game UI style” prompts. Name the target component type first, then specify states, content regions, density, and anti-drift constraints.

In-game UI constraints:

- Do not replace readable UI panels with cinematic backgrounds; gameplay UI needs quiet surfaces more than spectacle.
- Do not replace the Legend material language with a generic glossy mobile-game template. Mobile touch affordances can be clear and generous while the frame remains rough, layered, and functional.
- Avoid oversized decoration that steals space from item grids, descriptions, tab labels, close buttons, or action buttons.
- Avoid noisy texture directly behind dense Chinese text; use dark translucent backing strips when text sits over a scene or map.
- Keep close buttons, arrows, tabs, claim buttons, and item slots visually consistent across a panel set.
- Maintain pixel-era readability: compact but not cramped, high contrast, strong row alignment, and no tiny AI-like fake text.
- When redesigning a UI screenshot, preserve the existing functional structure unless the user asks for a new interaction layout.

Bad Reference Signals From This Batch:

- Avoid frames that feel like generic high-fantasy fantasy rather than Legend PC client UI.
- Avoid giant dragon heads or dragon bodies that dominate the corners and steal space from the content area.
- Avoid overly empty centers with no believable game function or no room for dense Chinese information.
- Avoid layouts that look like decorative picture frames first and functional interface panels second.
- Avoid heavily dark, smoky, or misty backgrounds when the panel needs crisp readability.
- Avoid ornate side sculptures that push inward and make the usable area feel cramped.
- Avoid gold-on-black luxury styling that reads as premium fantasy art but not as a real legend-style gameplay window.
- Avoid red-curtain, gift-box, or stage-like presentation when the asset is meant to be a practical in-game panel.
- Avoid making the frame so elaborate that tabs, buttons, and content feel secondary.

Panel prompt additions:

```text
复古传奇手游功能内页。题字直接落在暗石面，笔画有轻重，字后石纹收淡。方槽上沿向槽内投短影，灰石按键的上折面窄亮，外沿以一道暗缝收住。
只画当前原型已有的控件，保留指定的框体、题字载体与状态。仅做内页时不补整窗外壳。
不要做成宣传海报，不要铺满火焰和粒子，不要让装饰压缩功能区域，不要把文字放在复杂背景上。
```

