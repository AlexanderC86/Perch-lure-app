"""UK perch lure decision aid. Run: py -m streamlit run perch_lure_adviser.py"""
import streamlit as st

st.set_page_config(page_title='UK Perch Lure Adviser', page_icon='🎣', layout='wide')

METHODS = {
 'Spinning': ('Inline spinners, spoons, spinnerbaits, chatterbaits, spintails and small blade baits', 'Steady retrieve with speed changes; cover water and search for active perch.', 'Open water, margins and light flow'),
 'Jigging': ('Paddle-tail shads, curly-tail grubs, pintails, crayfish, creatures and micro soft plastics on jigheads', 'Let the lure reach the desired depth, lift or hop, then pause on a controlled line.', 'Edges, shelves and bottom transitions'),
 'Texas rig': ('Weedless worms, craws, creatures, paddle tails and stickbaits', 'Pitch into weed or timber; let it fall, then hop or drag slowly.', 'Weed, branches and snaggy cover'),
 'Carolina rig': ('Floating worms, small creatures, fry imitations and buoyant soft plastics', 'Drag the weight along the bottom with pauses; the bait follows on a leader.', 'Open gravel, silt and gradual slopes'),
 'Free rig': ('Craws, creatures, worms, small shads and stickbaits', 'Let the free-running weight fall first, then allow the lure to glide or flutter.', 'Edges of cover and mixed bottom'),
 'Jika rig': ('Compact craws, creatures and weedless finesse plastics', 'Pitch vertically into gaps; shake or hop with short lifts.', 'Tight cover and small holes in weed'),
 'Cheb rig': ('Grubs, shads, worms, craws and creature baits on articulated hooks', 'Hop or drag along the bottom; vary hook style for snags.', 'Mixed bottoms, canals and rivers'),
 'Wacky rig': ('Soft stick worms, finesse worms and slender soft plastics', 'Cast near cover; let both ends flutter on a slack-but-watched line.', 'Calm margins and sheltered structure'),
 'Crankbaits': ('Shallow/mid/deep-diving crankbaits, small minnows and jerkbaits', 'Retrieve to the lure’s running depth, pause or deflect off safe structure.', 'Searching shelves, walls and open lanes'),
 'Drop shot': ('Pintails, micro minnows, worms, fry imitations and small creatures', 'Hold the weight near the bottom and quiver the bait with minimal travel.', 'Boats, bridge supports, deep edges and inactive fish'),
}

VENUES = {
 'Small river': {'Spinning':3,'Jigging':3,'Texas rig':3,'Carolina rig':1,'Free rig':2,'Jika rig':2,'Cheb rig':3,'Wacky rig':1,'Crankbaits':3,'Drop shot':2},
 'Big river': {'Spinning':3,'Jigging':4,'Texas rig':2,'Carolina rig':3,'Free rig':2,'Jika rig':2,'Cheb rig':4,'Wacky rig':1,'Crankbaits':3,'Drop shot':3},
 'Canal': {'Spinning':3,'Jigging':4,'Texas rig':3,'Carolina rig':2,'Free rig':3,'Jika rig':3,'Cheb rig':4,'Wacky rig':3,'Crankbaits':3,'Drop shot':4},
 'Stillwater': {'Spinning':4,'Jigging':4,'Texas rig':3,'Carolina rig':3,'Free rig':3,'Jika rig':3,'Cheb rig':3,'Wacky rig':3,'Crankbaits':4,'Drop shot':4},
 'Reservoir': {'Spinning':4,'Jigging':4,'Texas rig':2,'Carolina rig':3,'Free rig':2,'Jika rig':2,'Cheb rig':4,'Wacky rig':1,'Crankbaits':4,'Drop shot':4},
}

LURE_GUIDE = [
 ('Paddle-tail shad', '3–9 cm', 'Jigging, Texas rig, Cheb rig, Free rig', 'All-round baitfish imitation; good for covering depth.'),
 ('Curly-tail grub', '3–8 cm', 'Jigging, Cheb rig, Carolina rig', 'Strong action at slow speed; useful in coloured water.'),
 ('Pintail / finesse minnow', '3–8 cm', 'Drop shot, Jigging, Cheb rig', 'Subtle movement for cold, clear or pressured venues.'),
 ('Soft worm / stickbait', '5–12 cm', 'Wacky rig, Texas rig, Carolina rig, Free rig', 'Slow flutter or drag when perch will not chase.'),
 ('Crayfish / creature bait', '4–9 cm', 'Texas rig, Jika rig, Free rig, Cheb rig, Carolina rig', 'Bottom-oriented profile around rock, weed and timber.'),
 ('Micro insect / larva / fry', '2–5 cm', 'Drop shot, Jigging', 'Downsize when fish are small or highly pressured.'),
 ('Inline spinner', 'Size 0–3', 'Spinning', 'Easy searching lure with flash and vibration.'),
 ('Spoon / casting metal', '3–12 g', 'Spinning', 'Longer casting, fluttering fall and flash.'),
 ('Spinnerbait / chatterbait', 'Compact perch sizes', 'Spinning', 'Vibration and flash; useful around sparse cover.'),
 ('Blade bait / spintail', '3–15 g', 'Spinning, Jigging', 'Compact, vibrating option for deeper or coloured water.'),
 ('Shallow crankbait', '3–6 cm', 'Crankbaits', 'Search margins, canal shelves and shallow runs.'),
 ('Medium/deep crankbait', '4–8 cm', 'Crankbaits', 'Probe drop-offs or deeper edges at a controlled depth.'),
 ('Minnow / jerkbait', '4–9 cm', 'Crankbaits', 'Twitch-pause presentation for fish following baitfish.'),
 ('Topwater popper / pencil', '3–7 cm', 'Spinning', 'Surface option in warm, calm conditions with visible feeding.'),
 ('Soft swimbait / larger shad', '8–12+ cm', 'Jigging, Texas rig, Cheb rig', 'Selective option when larger perch are targeting bigger prey.'),
]

st.title('🎣 UK Perch Lure Adviser')
st.write('Pick your venue and conditions to get **ranked methods, lure families, colours and a practical starting plan**. These are informed heuristics, not guaranteed catches.')

with st.sidebar:
    st.header('Your session')
    venue = st.selectbox('Venue', list(VENUES))
    clarity = st.select_slider('Water clarity', options=['Very clear','Clear','Slightly coloured','Murky','Very murky'], value='Clear')
    light = st.selectbox('Light / weather', ['Bright sunshine','Broken cloud','Overcast / dull','Dawn / dusk','Dark / very low light'])
    depth = st.selectbox('Target depth', ['Shallow (<1 m)','Mid-water (1–3 m)','Deep (>3 m)'])
    flow = st.selectbox('Flow', ['Still / negligible','Gentle','Moderate','Fast'])
    cover = st.selectbox('Main feature', ['Open water','Weed','Snags / wood','Rocks / hard bottom','Boats / bridges / walls','Drop-off / shelf'])
    activity = st.selectbox('Fish behaviour', ['Unknown','Active / chasing','Neutral','Inactive / cold / pressured'])
    size = st.selectbox('Target', ['Numbers / any perch','Mixed sizes','Larger perch'])

scores = VENUES[venue].copy()
reasons = {m:[f'Suits {venue.lower()} as a starting option'] for m in METHODS}

def add(names, amount, reason):
    for name in names:
        scores[name] += amount
        reasons[name].append(reason)

if cover == 'Weed': add(['Texas rig','Jika rig','Free rig'],4,'Weedless or compact presentation around vegetation')
if cover == 'Snags / wood': add(['Texas rig','Jika rig','Free rig'],4,'Less exposed hook around snaggy cover')
if cover == 'Rocks / hard bottom': add(['Cheb rig','Carolina rig','Jigging'],3,'Good bottom contact and depth control')
if cover == 'Boats / bridges / walls': add(['Drop shot','Jika rig','Wacky rig'],4,'Precise presentation beside vertical structure')
if cover == 'Drop-off / shelf': add(['Jigging','Cheb rig','Crankbaits','Drop shot'],3,'Can work an identifiable depth change')
if cover == 'Open water': add(['Spinning','Crankbaits','Jigging'],3,'Covers water to locate roaming fish')
if activity == 'Active / chasing': add(['Spinning','Crankbaits','Jigging'],4,'Moving lures search for feeding perch')
if activity == 'Inactive / cold / pressured': add(['Drop shot','Carolina rig','Free rig','Wacky rig'],4,'Slower, longer presentations')
if activity == 'Neutral': add(['Jigging','Cheb rig','Drop shot'],2,'Flexible speeds and pauses')
if depth == 'Deep (>3 m)': add(['Jigging','Cheb rig','Drop shot','Carolina rig'],3,'Bottom contact and deeper presentation')
if depth == 'Shallow (<1 m)': add(['Spinning','Crankbaits','Texas rig','Wacky rig'],2,'Can work the upper water column')
if flow == 'Fast': add(['Jigging','Cheb rig','Spinning'],3,'Easier to maintain control in flow')
if flow == 'Still / negligible': add(['Wacky rig','Drop shot','Free rig'],1,'Allows a slow fall or stationary presentation')
if clarity in ['Murky','Very murky']: add(['Spinning','Crankbaits','Jigging'],2,'Vibration and movement can help fish locate a lure')
if clarity in ['Very clear','Clear']: add(['Drop shot','Wacky rig','Carolina rig'],2,'Subtle presentation can help in clear water')

if clarity in ['Very clear','Clear']:
    colours = ['Translucent silver / pearl','Roach or bleak pattern','Green pumpkin / natural brown']
    colour_why = 'Clear water favours a realistic outline and subtle colour, especially under strong light.'
elif clarity == 'Slightly coloured':
    colours = ['Pearl white','Motor oil / green pumpkin','Perch pattern with a contrast tail']
    colour_why = 'Begin natural, then increase contrast if visibility is poor.'
else:
    colours = ['Black / black-blue','Chartreuse / firetiger','Orange / bright white']
    colour_why = 'A dark silhouette or high-visibility accent can help in coloured water; compare both approaches.'
if light in ['Overcast / dull','Dawn / dusk','Dark / very low light']:
    colours = list(dict.fromkeys(['Black / dark silhouette','Chartreuse or orange accent'] + colours))
    colour_why += ' Low light makes silhouette and contrast worth testing.'
elif light == 'Bright sunshine' and clarity in ['Very clear','Clear']:
    colours = list(dict.fromkeys(['Translucent / clear glitter','Natural baitfish silver'] + colours))

if size == 'Numbers / any perch': lure_size = '2–6 cm soft plastics or small size 0–2 spinners'
elif size == 'Mixed sizes': lure_size = '4–8 cm soft plastics or 3–6 cm hardbaits'
else: lure_size = '6–12 cm soft plastics or 5–9 cm hardbaits; fewer bites may result'

ranked = sorted(scores, key=lambda m:(-scores[m],m))
primary = ranked[0]
secondary = next(m for m in ranked[1:] if m != primary)

st.subheader('Your recommended starting plan')
c1,c2,c3 = st.columns(3)
c1.metric('First method',primary)
c2.metric('Backup method',secondary)
c3.metric('Suggested size',lure_size)
st.info('**Colour starting points:** ' + ' · '.join(colours[:4]))
st.caption(colour_why + ' Depth, lure action and fish location often matter more than colour alone.')

for index,m in enumerate(ranked[:5],1):
    with st.expander(f'{index}. {m}  |  suitability score {scores[m]}', expanded=index==1):
        families, retrieve, best = METHODS[m]
        st.markdown(f'**Lures:** {families}')
        st.markdown(f'**How to fish it:** {retrieve}')
        st.markdown(f'**Typical use:** {best}')
        st.markdown('**Why it ranks here:** ' + '; '.join(reasons[m][-3:]))

st.subheader('On-the-bank decision sequence')
st.markdown('1. **Find the fish:** target cover, shade, baitfish, shelves and changes in depth.\n2. **Start with the top method:** match the lure to the depth and cover.\n3. **Test two colours:** one natural and one contrasting option if visibility permits.\n4. **Vary speed and pauses:** slow down if fish follow without committing.\n5. **Switch to the backup:** if there are no signs of fish, change area before endlessly changing colours.')

st.divider()
st.subheader('Complete lure family reference')
search = st.text_input('Search lures or rigs', placeholder='e.g. crayfish, spinner, drop shot')
for family, sizes, methods, note in LURE_GUIDE:
    if not search or search.lower() in (family+' '+methods+' '+note).lower():
        with st.expander(f'{family}  ·  {sizes}'):
            st.write('**Compatible approaches:** '+methods)
            st.write(note)

st.subheader('Method encyclopaedia')
for name,(lures, retrieve, use) in METHODS.items():
    with st.expander(name):
        st.write('**Lure families:** '+lures)
        st.write('**Presentation:** '+retrieve)
        st.write('**Where to try:** '+use)

st.warning('**UK rules and fish welfare:** In England and Wales, coarse fishing on rivers is generally closed 15 March–15 June inclusive; some canals and protected stillwaters also have restrictions. Check local byelaws, rod licence, fishing-rights permission and fishery-specific lure rules. Use suitable landing and unhooking equipment; where pike may take a lure, plan appropriate bite protection and safe handling.')
st.markdown('**Sources:** [GOV.UK close seasons](https://www.gov.uk/freshwater-rod-fishing-rules/when-and-where-you-can-fish) · [Canal & River Trust permits](https://canalrivertrust.org.uk/things-to-do/fishing/canal-and-river-fishing-faqs) · [UK perch lure techniques](https://fishingsession.co.uk/tackle/best/perch-lures/) · [UK lure colour guide](https://lureset.com/LURESET-Lure-Fishing-Blog/Best-Lure-Colours-for-Perch)')
st.caption('Recommendations are rule-based fishing suggestions, not live observations or product stock listings. Always adapt to venue rules and fish response.')
