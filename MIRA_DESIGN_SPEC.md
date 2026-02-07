# MIRA Design Specification
## Complete Component & Styling Reference

---

## Color Palette

| Token | Hex | Usage |
|-------|-----|-------|
| `--navy-900` | `#1E293B` | MIRA logo bg, sidebar icons |
| `--indigo-900` | `#312E81` | Mic button bg (idle) |
| `--indigo-50` | `#EEF2FF` | Sidebar active item bg |
| `--indigo-700` | `#4338CA` | Sidebar active item text/icon |
| `--red-500` | `#EF4444` | Science subject |
| `--indigo-500` | `#6366F1` | Math subject |
| `--teal-500` | `#14B8A6` | English subject |
| `--green-500` | `#22C55E` | Social subject, Quiz button |
| `--violet-500` | `#8B5CF6` | Hindi subject, User avatar |
| `--amber-100` | `#FEF3C7` | Join notification bg |
| `--amber-800` | `#92400E` | Join notification text |
| `--gray-500` | `#6B7280` | Secondary text, labels |
| `--gray-900` | `#111827` | Primary text |
| `--gray-200` | `#E5E7EB` | Borders |
| `--gray-50` | `#F9FAFB` | Input bg, subtle bg |

## Typography

| Element | Size | Weight | Color |
|---------|------|--------|-------|
| Page heading | 28px | semibold (600) | gray-900 |
| Section heading | 18px | semibold (600) | gray-900 |
| Body text | 15px | regular (400) | gray-700 |
| Nav item | 14px | medium (500) | gray-600 (inactive) / indigo-700 (active) |
| Label | 12px | medium (500) | gray-500 |
| Pill text | 14px | medium (500) | subject color |
| Input placeholder | 14px | regular (400) | gray-400 |
| Small text | 13px | regular (400) | gray-500 |

Font: Inter (or system sans-serif fallback)

---

## Component Inventory (38 Components)

### GLOBAL COMPONENTS

#### 1. MiraLogo
- Dark navy circle (32px) with white infinity (∞) icon
- "MIRA" text: bold 16px navy
- shadcn: Custom component
- Used in: Sidebar header, Mobile top bar, AI response header

#### 2. LanguageIndicator
- Text: "English · हिंदी · தமிழ்"
- Style: 14px, gray-500, languages separated by " · " (middle dot)
- Clickable to open language settings
- shadcn: Custom `<span>` or `Button variant="ghost"`

#### 3. FloatingUserAvatar
- Fixed position, right edge of viewport, vertically ~30% from top
- Purple circle (40px) with white initial letter "P"
- shadcn: `Avatar` + `AvatarFallback` with absolute positioning
- Desktop only

#### 4. AvatarStack
- Overlapping circular avatars (32px each)
- Overlap: -8px margin-left on each after first
- Optional: "+N" count text after stack
- shadcn: Custom flex container with `Avatar` components, negative margin

---

### SIDEBAR COMPONENTS

#### 5. AppSidebar
- Desktop: fixed left, 220px wide, full height, white bg, right border (gray-200)
- Mobile: shadcn `Sheet` side="left", 260px wide, with overlay backdrop
- shadcn: `Sheet` (mobile) + fixed div (desktop), or shadcn `Sidebar`

#### 6. SidebarHeader
- Flex row: MiraLogo (left) + collapse toggle icon button (right)
- Toggle icon: small square icon with horizontal lines
- Height: ~56px, padding: 16px horizontal
- shadcn: Custom header + `Button variant="ghost" size="icon"`

#### 7. SidebarNav
- "Menu Item" label: 11px, gray-500, uppercase tracking-wider, padding-left 16px
- Vertical list of SidebarNavItem components
- Gap: 4px between items
- Padding: 8px horizontal

#### 8. SidebarNavItem
- Flex row: icon (18px) + label text (14px medium)
- Height: 40px, padding: 0 12px, rounded-lg
- **Inactive**: gray-600 text, transparent bg
- **Active**: indigo-50 bg (#EEF2FF), indigo-700 text (#4338CA), icon filled
- **Hover**: gray-100 bg
- Icons: Compass (Explore), Lightbulb (Topics), FileText (Notes), BookOpen (Library)
- shadcn: Custom with `cn()` or use shadcn `SidebarMenuButton`

#### 9. SidebarChatHistory
- "Past Chats" label: 12px, gray-500, medium weight
- "+" button: right-aligned, gray icon, `Button variant="ghost" size="icon"`
- Flex row with justify-between
- Padding: 16px horizontal

#### 10. SidebarChatItem
- Plain text, 14px, gray-700
- Padding: 8px 16px
- Hover: gray-100 bg, rounded-md
- Truncate long titles with ellipsis
- shadcn: Custom list item or `Button variant="ghost"` full-width left-aligned

#### 11. SidebarUserProfile
- Fixed to sidebar bottom
- Flex row: Avatar (40px with image) + column (name bold 14px + email 12px gray)
- Padding: 16px, top border (gray-100)
- shadcn: `Avatar` + `AvatarImage` + text

---

### TOP BAR COMPONENTS

#### 12. DesktopTopBar (Chat view only)
- Sticky top, white bg, bottom border gray-200
- Left: SidebarHeader area (handled by sidebar)
- Right: LanguageIndicator + `Button variant="ghost" size="icon"` with MoreHorizontal icon
- Height: ~56px
- Only visible in chat view, not on home page

#### 13. MobileTopBar
- Sticky top, white bg
- Left: hamburger icon (Menu icon, `Button variant="ghost" size="icon"`)
- Center: "+" button (`Button variant="ghost" size="icon"`, Plus icon)
- Right: MiraLogo (icon only, no text)
- Height: ~48px, padding: 0 12px

---

### HOME PAGE COMPONENTS

#### 14. HeroSection
- Centered container, max-width 700px
- Heading: "Ready to learn? Ask anything!" - 28px semibold gray-900, text-center
- Subtitle: LanguageIndicator component, centered, margin-top 8px
- Margin-bottom: 32px

#### 15. VoiceInputArea
- Centered container, max-width 640px
- Relative positioning (mic button overlaps top)
- Contains: MicButton (absolute, top, centered) + input container
- Input container: rounded-2xl border gray-200, bg gray-50, padding 48px top (for mic overlap), 16px bottom

#### 16. MicButton
- Circle: 56px diameter (desktop), 48px (mobile)
- Background: indigo-900 (#312E81)
- Icon: white Mic icon (24px)
- Shadow: `shadow-lg`
- **Idle state**: solid color, no animation
- **Recording state**: pulsing ring animation (scale pulse), possibly color shift
- **Hover**: slight scale-up (1.05)
- Position: absolute, centered horizontally, overlapping top of input container by 50%
- shadcn: Custom `Button` with `rounded-full` + absolute positioning

#### 17. AudioWaveform
- Horizontal row of vertical bars, centered in input area
- ~40-50 bars visible
- Each bar: 2-3px wide, rounded-full ends, gray-500 color
- Heights: vary 4px to 40px based on audio RMS levels
- Gap: 3-4px between bars
- Container: ~400px wide, ~50px tall, centered
- Animated: bars update in real-time during recording
- Custom component (canvas or div-based)

#### 18. ChatInput
- Flex row inside input container
- Left: "+" icon button (gray-400, 20px icon, `Button variant="ghost" size="icon"`)
- Center: `Input` - no border, transparent bg, 14px, placeholder "Type anything..."
- Right: Send button - small circle (32px), gray-300 border, up-arrow icon (ArrowUp), gray-500
  - **Active** (has text): darker icon, possibly filled bg
- **Home variant**: inside rounded-2xl container, flat bottom
- **Chat variant**: standalone pill-shaped (rounded-full), white bg, border gray-300, height 48px
- shadcn: `Input` (unstyled) inside custom container

#### 19. StudentSelector
- Flex row, right-aligned (home) or right-aligned below input (chat)
- "Student:" label - 13px, gray-500
- Avatar - 36px circle with image, green ring border (2px solid green-400)
- "+" button - gray-400, Plus icon, `Button variant="ghost" size="icon"` (20px)
- Gap: 8px between elements
- shadcn: `Avatar` + `AvatarImage` + custom ring

#### 20. ExploreSection
- Container below voice input, centered, max-width 700px
- Margin-top: 48px
- Contains: header row + SubjectPills + TopicCards

#### 21. GradeSelector
- Text: "CBSE | Class 10" + ChevronDown icon
- Style: 14px, gray-600, clickable
- shadcn: `Select` or `DropdownMenu` with `DropdownMenuTrigger`

#### 22. SubjectPills
- Horizontal flex row, gap 12px, flex-wrap on mobile
- Scrollable horizontally if overflow
- Desktop: full pills with icon + text
- Mobile: "All Subjects" dropdown + icon-only circles

#### 23. SubjectPill
- **Desktop**: rounded-full, border-2, px-4 py-2, flex row gap-2
  - Icon (16px) + label text (14px medium)
  - Border and text color match subject color
  - "All Subjects": border-gray-700, text-gray-700 (no icon)
  - **Active/selected**: filled bg with white text (toggle behavior)
- **Mobile**: 32px circle, solid subject-color bg, white icon inside, no text
- shadcn: `Toggle` or `ToggleGroup` with custom styling, or `Badge`

#### 24. TopicCard
- White bg, rounded-xl, border gray-200 or shadow-sm
- Padding: 24px
- Width: 100% of container
- Margin-bottom: 16px between cards
- shadcn: `Card` + `CardContent`

#### 25. TopicAvatarRow
- Flex row: AvatarStack (3 avatars, 28px each) + "+N learnt this topic" text (13px gray-500)
- Margin-top: 16px after question text
- Gap: 8px between stack and text

#### 26. LearnButton
- Text: "Learn this topic"
- Style: outline, gray-700 border, gray-700 text, rounded-lg, px-6 py-2
- shadcn: `Button variant="outline"`

#### 27. QuizButton
- Text: "Yes, Take a quiz!"
- Icon: Check icon (left of text)
- Style: green-500 bg, white text, rounded-lg, px-6 py-2
- shadcn: `Button` with custom green color class

---

### CHAT VIEW COMPONENTS

#### 28. ChatContainer
- Flex column, full height between top bar and bottom input
- Overflow-y: auto (scrollable)
- Padding: 24px horizontal, 16px vertical
- Max-width: 800px, centered

#### 29. ChatTopBar
- Same as DesktopTopBar (#12) but specific to chat context
- Shows language indicator + overflow menu

#### 30. UserMessageBubble
- Flex column, items-end (right-aligned)
- Bubble: bg gray-100 (#F3F4F6), rounded-2xl, px-5 py-3, max-width 80%
- Text: 15px, gray-900
- Below bubble: StudentSelector (compact: "Student:" + single avatar)
- Margin-bottom: 24px

#### 31. AIResponseBlock
- Flex column, items-start (left-aligned)
- No bubble background (flat inline)
- Contains: AIResponseHeader + content + FollowUpSuggestions + MessageActionBar
- Margin-bottom: 24px, max-width 90%

#### 32. AIResponseHeader
- Flex row, gap 8px
- MiraLogo icon (28px navy circle with ∞)
- TTS button: 28px circle, gray-200 bg, Volume2 icon (gray-600)
  - shadcn: `Button variant="ghost" size="icon"` with rounded-full
- Margin-bottom: 12px

#### 33. MarkdownRenderer
- Renders AI response text with proper formatting
- Paragraphs: 15px, gray-700, line-height 1.7, margin-bottom 8px
- Bullet lists: disc style, padding-left 24px, 8px gap between items
- Bold text: font-semibold
- Code: bg gray-100, rounded, px-1.5 py-0.5, mono font
- shadcn: Use `prose` class from @tailwindcss/typography or custom

#### 34. FollowUpSuggestion
- Clickable text block
- Text: 15px, gray-900, with ArrowUpRight icon (14px) at end
- Hover: underline or bg gray-50
- Padding: 8px 0 (vertical spacing between suggestions)
- On click: fills the chat input with the suggestion text
- shadcn: `Button variant="link"` or custom styled div

#### 35. MessageActionBar
- Flex row, gap 4px, margin-top 12px
- 4 icon buttons:
  - Copy (Clipboard icon)
  - ThumbsUp
  - ThumbsDown
  - Share2 or RefreshCw (regenerate)
- Each: `Button variant="ghost" size="icon"`, 32px, gray-500 icon (18px)
- Hover: gray-700 icon, gray-100 bg

#### 36. StudentJoinNotification
- Centered in chat flow (between messages)
- Yellow/amber pill: bg amber-100 (#FEF3C7), text amber-800 (#92400E)
- Rounded-full, px-4 py-1.5, 13px font, medium weight
- Text: "Student Koala joined the chat!"
- Margin: 8px vertical
- shadcn: `Badge` with custom amber colors or custom component

#### 37. ChatBottomBar
- Fixed/sticky to bottom of chat area
- Flex row, gap 12px, padding 16px
- Left: MicButton (smaller, 44px, blue/indigo filled circle, white mic icon)
- Right: Input container (pill-shaped, rounded-full, border gray-300, white bg, flex-1)
  - Inside: "+" button + Input + Send button
- shadcn: Custom layout with `Input`

#### 38. MultiStudentBar
- Below ChatBottomBar, right-aligned
- "Student:" label + AvatarStack (4 avatars, 32px)
- Current user avatar has colored ring (green-400 or indigo-500 border-2)
- Padding: 8px 16px

---

## Page Layouts

### Desktop Home (Screenshot 1 & 2)
```
┌─────────────┬──────────────────────────────────────┐
│  SIDEBAR    │         MAIN CONTENT                  │
│  220px      │         centered, max-w-700           │
│             │                                       │
│  Logo+Toggle│    "Ready to learn? Ask anything!"    │
│  ─────────  │      English · हिंदी · தமிழ்          │
│  Menu Item  │                                       │
│  ● Explore  │           [MIC BUTTON]                │
│  ◇ Topics   │    ┌─────────────────────────┐        │
│  ◇ Notes    │    │  (waveform if recording) │   [P] │
│  ◇ Library  │    │  + Type anything...    ↑ │        │
│             │    └─────────────────────────┘        │
│  Past Chats+│              Student: (●) +           │
│  Vocab Drill│                                       │
│  Photo Quiz │    Explore          CBSE|Class 10 ∨   │
│  Procrast.. │    [All][Science][Math][Eng][Soc][Hi] │
│             │    ┌─────────────────────────┐        │
│             │    │ Do you know why carbon...│        │
│  ──────────│    │ (●)(●)(●) +7 learnt      │        │
│  (●) Paridhi│    │ [Learn] [✓ Take quiz!]  │        │
│  email      │    └─────────────────────────┘        │
└─────────────┴──────────────────────────────────────┘
```

### Desktop Chat (Screenshot 3)
```
┌─────────────┬──────────────────────────────────────┐
│  SIDEBAR    │  MIRA    English·हिंदी·தமிழ்  ...    │
│  220px      │  ────────────────────────────────     │
│             │                                       │
│  (same)     │    ┌─ Explain photosynthesis ─┐  [P] │
│             │    └─────────────────────────┘       │
│             │                    Student: (●)       │
│             │                                       │
│             │  (∞)(🔊)                              │
│             │  Photosynthesis is how plants...      │
│             │  • Plants take water...               │
│             │  • They take carbon dioxide...        │
│             │                                       │
│             │  Tell me the equation... ↗            │
│             │  Tell me about... in detail ↗         │
│             │  Explain graphically ↗                │
│             │  [📋][👍][👎][🔄]                     │
│             │                                       │
│             │  ┌─Student Koala joined!──┐           │
│             │  └─Student Elephant joined!┘          │
│             │                                       │
│             │  (🎤) + Tell me about photo...    ↑   │
│             │              Student: (●)(●)(●)(P)    │
└─────────────┴──────────────────────────────────────┘
```

### Mobile Home (Screenshot 4)
```
┌──────────────────────┐
│ ≡    +          (∞)  │  ← MobileTopBar
│                      │
│ Ready to learn?      │
│ Ask anything!        │
│ English·हिंदी·தமிழ்  │
│                      │
│      [MIC]           │
│  |||||||||||||||||||  │  ← waveform
│  + Type anything.. ↑ │
│      Student: (●) +  │
│                      │
│ Explore  CBSE|10 ∨   │
│ [All∨][Aa][🔬][::][अ][☺]│ ← icon-only pills
│                      │
│ Do you know why...   │
│ (●)(●)(●) +7 learnt  │
│ [Learn] [✓ Quiz!]    │
│                      │
│ Do you know the...   │
│ (●)(●)(●) +12 learnt │
└──────────────────────┘
```
