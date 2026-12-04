import math, json
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment

OUT = '/home/user/MMS/showroom/samples/RILEY_MMS_Takeoff.xlsx'
SRC1 = 'A-3 1st floor plan (PDF p5)'
SRC2 = 'A-3 2nd floor plan (PDF p5)'
WASTE = 1.10

# Base by room: (floor, room, size, perimeter LF, [(deduction, LF)], confidence, method, note)
R = [
 ('1st', 'Enlarged bedroom #2', "11'9\" x 12'2\"", 2*(11.75+12.17), [('Door R02', 2.67)], 'Rough Estimate', 'Labeled room size', ''),
 ('1st', 'Closet under stair', "3'5\" x 2'1\"", 2*(3.4+2.06), [('Door R03', 2.33)], 'Needs Review', 'Scaled (25 px/ft)', 'Tiny closet; confirm base wanted'),
 ('1st', 'Renovate bathroom', "13'6\" x 8'0\"", 2*(13.5+8.0), [('Tub alcove', 8.8), ('Double vanity', 6.0), ('Shower opening', 3.6), ('Door R04', 2.33)], 'Needs Review', "Scaled; 8'-0 3/4\" dimensioned", 'Tub, vanity and shower deductions estimated'),
 ('1st', 'Enlarged closet', "5'6\" x 11'7\"", 2*(5.5+11.58), [('Pocket R05', 2.33)], 'Rough Estimate', 'Labeled room size', ''),
 ('1st', 'Living / dining (open) + hall to primary suite', 'Open plan', 113.0,
  [('Rear pair R01', 6.0), ('Front entry (untagged)', 3.0), ('Fireplace', 7.5), ('Carport door (untagged)', 2.7), ("Kitchen opening 9'-3 1/4\"", 9.27), ('Stair opening', 3.5), ('Bath door R04', 2.33)],
  'Needs Review', "Wall runs scaled; 14'-3\", 5'-6\", 2'-5\", 9'-3 1/4\" dimensioned", 'Largest room: walk it with the builder'),
 ('1st', 'Kitchen', "13'0\" x 11'7\"", 2*(13.0+11.58), [("Opening to living 9'-3 1/4\"", 9.27), ('Cabinets (3 walls) + pantry cab', 39.9)], 'Needs Review', 'Scaled', 'Cabinets on 3 walls; no base assumed'),
 ('2nd', 'West bedroom (labeled "Bedroom #3")', "11'9\" x 10'0\"", 2*(11.75+10.0), [('Door R06', 2.67), ('Bypass R09', 5.0)], 'Rough Estimate', 'Labeled room size', ''),
 ('2nd', 'West bedroom closet', "7'8\" x 2'0\"", 2*(7.7+2.0), [('Bypass R09', 5.0)], 'Rough Estimate', 'Scaled (32.5 px/ft)', ''),
 ('2nd', 'Loft + hall', 'Open, L-shape', 51.5, [('Door R06', 2.67), ('Door R07', 2.67), ('Door R08', 2.33)], 'Needs Review', "Wall runs scaled; 16'-5 1/2\" and 9'-0 1/4\" dimensioned", 'Stair guard sides (15 LF) not based; see RFI'),
 ('2nd', 'Bathroom (2nd floor)', "5'5 1/2\" x 8'9\"", 2*(5.46+8.8), [('Tub alcove', 10.1), ('Vanity', 3.0), ('Door R08', 2.33)], 'Rough Estimate', "5'-5 1/2\" dimensioned", '2x6 plumbing wall on the bedroom side'),
 ('2nd', 'East bedroom #3', "12'3\" x 14'6\"", 2*(12.25+14.5), [('Door R07', 2.67), ('Bypass R10', 5.0), ('Bypass R11', 5.0)], 'Rough Estimate', 'Labeled room size', ''),
 ('2nd', 'East closet 1', "6'5\" x 2'6\"", 2*(6.42+2.5), [('Bypass R10', 5.0)], 'Rough Estimate', "6'-5\" dimensioned", ''),
 ('2nd', 'East closet 2', "6'6\" x 2'6\"", 2*(6.52+2.5), [('Bypass R11', 5.0)], 'Rough Estimate', "6'-6 1/4\" dimensioned", ''),
]
EXCL = ['Existing primary suite (no-work area)', 'Existing closet (no-work area)', 'Existing laundry (no-work area)',
        'Existing bathroom (no-work area)', 'Existing carport', 'New front porch (exterior)']

base_rows, net_tot = [], 0
for fl, n, size, per, ded, conf, meth, note in R:
    d = sum(x for _, x in ded); net = max(0, per - d); net_tot += net
    base_rows.append([fl, n, size, round(per, 1), '; '.join(f'{a} {b}' for a, b in ded), round(d, 1), round(net, 1),
                      SRC1 if fl == '1st' else SRC2, meth, conf, note])
base_gross = net_tot * WASTE
base_sticks = math.ceil(base_gross / 16)

# Doors
o = json.load(open('/home/user/MMS/showroom/samples/riley_takeoff.json'))
SKU = {'R03': ('7200015', 119.95), 'R04': ('7200015', 119.95), 'R08': ('7200010', 119.95), 'R06': ('7200030', 119.95),
       'R07': ('7200035', 119.95), 'R05': ('8002468', 115.00)}
door_rows, cas_rows, sides_std, loose = [], [], 0, 0.0
for d in o['doors']:
    oid = d['mark'].split()[0]; sched = d['mark'].split()[1]
    w, h, k = d['width_in'], d['height_in'], d['kind']
    code = f"{w//12}{w%12}{h//12}{h%12}" + (' PR' if k == 'pair' else '')
    ext = d['location'] == 'exterior'
    hand = d['hand'] if k == 'swing' else k.title()
    jamb = 'Measure (existing wall)' if 'existing' in d['jamb_note'] else ('Pocket frame' if k == 'pocket' else '4-9/16')
    hw = ('Entry + dummy (special order)' if ext else 'None (bypass track kit)') if k in ('pair', 'bypass') else \
         ('Pocket pull - REVIEW' if k == 'pocket' else ('Privacy 5600260' if 'bath' in d['room'].lower() else 'Passage 5600250'))
    sku, price = SKU.get(oid, ('REVIEW', None))
    status = 'Good - Advantage' if sku != 'REVIEW' else 'Needs Review'
    if oid == 'R02': sku, status = '7200035 (LH) / 7200030 (RH)', 'Needs Review - set hand'; price = 119.95
    door_rows.append([oid, sched, code, d['room'], 'Exterior' if ext else 'Interior', k.title(), hand, jamb, d['style'], hw, sku, price, status, d['confidence']])
    sides = 0 if k == 'cased' else (1 if (ext or k == 'bypass') else 2)
    if w <= 36 and not ext:
        sides_std += sides; cas_rows.append([oid, code, k.title(), sides, 'Casing set (1003398)', '', ''])
    else:
        lf = (2*h + w) / 12 + 0.5
        loose += lf * sides; cas_rows.append([oid, code, k.title(), sides, 'Loose 17\' casing', round(lf, 2), round(lf*sides, 2)])
sets = math.ceil(sides_std / 2)

win_rows, win4, win3 = [], 0.0, 0.0
for wn in o['windows']:
    e4 = (2*wn['height_in'] + 2*wn['width_in']) / 12 + 0.67; e3 = (2*wn['height_in'] + wn['width_in']) / 12
    win4 += e4 * wn['qty']; win3 += e3 * wn['qty']
    win_rows.append([wn['mark'], wn['qty'], '3050', f"{wn['width_in']} x {wn['height_in']}", wn['type'], wn['room'], round(e4, 2), round(e3, 2),
                     'None - special order', wn['source'], wn['confidence']])
for wn in win_rows:
    cas_rows.append([f"Window {wn[0]} x{wn[1]}", '3050', 'Window', '4 sides', 'Loose 17\' casing', wn[6], round(wn[6]*wn[1], 2)])

def sticks(lf, L): return math.ceil(lf * WASTE / L)
c4 = sticks(loose + win4, 17); c3 = sticks(loose + win3, 17)

P = {'door': 119.95, 'pf': 115.00, 'set': 23.95, 'cas': 0.69, 'base': 0.59, 'pass': 16.19, 'priv': 17.09}
summ = [
 ['Prehung 2-panel singles (2468 x3, 2868 x3)', 6, 'EA', '7200015 x2, 7200010, 7200030, 7200035, R02 TBD', P['door'], 6*P['door'], 'Schedule 03 x3, 04 x3', 'Confirmed count', 'R02 hand VERIFY: 7200035 if LH, 7200030 if RH'],
 ['Pocket door frame 2468', 1, 'EA', '8002468', P['pf'], P['pf'], 'Schedule 05', 'Confirmed', 'Slab not on frame line: REVIEW'],
 ['Pocket slab 2468, 2-panel', 1, 'EA', 'REVIEW', None, None, 'Schedule 05', 'Needs Review', 'Pick slab'],
 ['Bypass 5068 (double sliding)', 3, 'EA', 'REVIEW', None, None, 'Schedule 06', 'Confirmed count', 'Quote slabs + track kit separately'],
 ['Exterior pair 6068 fiberglass full lite', 1, 'EA', 'REVIEW', None, None, 'Schedule 02', 'Confirmed count', 'Existing wall: measure jamb'],
 ['Total doors in scope', 11, 'EA', '', None, None, 'Roll-up #01 excluded', 'Confirmed', 'Untagged 1F doors: RFI'],
 ['Windows 3050 single hung, impact', 8, 'EA', 'REVIEW', None, None, 'Window schedule A; 3 tags 1F, 5 tags 2F', 'Confirmed count', 'Not on Advantage; special order'],
 ['PFJ 9e casing set 6/8', sets, 'SET', '1003398', P['set'], sets*P['set'], f'{sides_std} door sides / 2', 'Calculated', '1 set (5 pcs) = both sides of 1 door'],
 ['PFJ 9e casing 3-1/4" 17\', +10% (4-sided windows)', c4*17, 'LF', '1000398', P['cas'], c4*17*P['cas'], f'{c4} sticks; {round(loose+win4,1)} LF net', 'Calculated', f'3-sided windows: {c3} sticks ({c3*17} LF)'],
 ['MDF L163e base 5-1/4" 16\', +10%', base_sticks*16, 'LF', '2000164', P['base'], base_sticks*16*P['base'], f'{base_sticks} sticks; {round(net_tot,1)} LF net, {round(base_gross,1)} gross', 'Rough Estimate', 'Renovate + new areas only; no-work areas excluded'],
 ['Noe Valley Mushroom SN passage', 4, 'EA', '5600250', P['pass'], 4*P['pass'], 'R02, R03, R06, R07', 'Confirmed', 'Owner selects hardware (note 3)'],
 ['Noe Valley Mushroom SN privacy', 2, 'EA', '5600260', P['priv'], 2*P['priv'], 'R04, R08 (baths)', 'Confirmed', ''],
]
priced = sum(r[5] for r in summ if r[5])

wb = Workbook(); wb.remove(wb.active)
H = PatternFill('solid', fgColor='1F4E78'); HF = Font(color='FFFFFF', bold=True); B = Font(bold=True)
def sheet(title, head, data, widths, money=()):
    ws = wb.create_sheet(title); ws.append(head)
    for r in data: ws.append(r)
    for c in ws[1]: c.fill = H; c.font = HF; c.alignment = Alignment(wrap_text=True, vertical='center')
    for i, w in enumerate(widths): ws.column_dimensions[chr(65+i)].width = w
    for col in money:
        for row in ws.iter_rows(min_row=2, min_col=col, max_col=col):
            for c in row: c.number_format = '$#,##0.00'
    ws.freeze_panes = 'A2'; return ws

ws = sheet('Summary', ['Item', 'Qty', 'Unit', 'Advantage SKU', 'Unit price', 'Ext', 'Source', 'Confidence', 'Notes'], summ,
           [44, 7, 6, 30, 11, 11, 34, 16, 46], money=(5, 6))
ws.append([]); ws.append(['Priced subtotal (Advantage lines only)', '', '', '', '', round(priced, 2), 'REVIEW lines are not priced', '', ''])
ws.cell(ws.max_row, 1).font = B; ws.cell(ws.max_row, 6).font = B; ws.cell(ws.max_row, 6).number_format = '$#,##0.00'

sheet('Doors', ['Opening', 'Sched', 'Size', 'Room', 'Int/Ext', 'Kind', 'Hand', 'Jamb', 'Spec', 'Hardware', 'SKU', 'Price', 'Status', 'Confidence'],
      door_rows, [8, 6, 9, 40, 9, 8, 8, 20, 46, 26, 26, 10, 22, 11], money=(12,))
sheet('Windows', ['Mark', 'Qty', 'Size', 'W x H (in)', 'Type', 'Rooms', 'Casing LF each (4-sided)', 'Casing LF each (3-sided)', 'Advantage match', 'Source', 'Confidence'],
      win_rows, [6, 5, 7, 11, 44, 40, 13, 13, 18, 40, 11])
ws = sheet('Casing', ['Opening', 'Size', 'Kind', 'Sides cased', 'Method', 'LF per side', 'LF total'], cas_rows, [18, 9, 9, 11, 22, 11, 10])
for r in [[], ['Door sides on casing sets', '', '', sides_std, f'{sets} sets'], ['Loose LF, doors', '', '', '', '', '', round(loose, 1)],
          ['Loose LF, windows 4-sided', '', '', '', '', '', round(win4, 1)], ['Loose +10%, 17\' sticks (4-sided)', '', '', '', '', '', f'{c4} sticks'],
          ['Alt: windows 3-sided', '', '', '', '', '', f'{c3} sticks']]: ws.append(r)
ws = sheet('Base by room', ['Floor', 'Room', 'Size', 'Perimeter LF', 'Deductions', 'Deduct LF', 'Net LF', 'Source', 'Method', 'Confidence', 'Notes'],
           base_rows, [6, 40, 16, 11, 70, 9, 8, 26, 34, 15, 36])
for r in [[], ['', 'TOTAL net', '', '', '', '', round(net_tot, 1)], ['', '+10% waste', '', '', '', '', round(base_gross, 1)], ['', "16' sticks", '', '', '', '', base_sticks], [],
          ['', 'Excluded (no work / exterior):']] + [['', x] for x in EXCL]: ws.append(r)

rfi = [
 ['1', 'R02 bedroom #2 door (1F)', 'Swing not clear at the stair corner', 'Confirm hand (MMS rule: back to hinges, swing direction)'],
 ['2', 'Untagged 1F doors', 'Front entry, carport-to-dining door, primary suite entry have no tags', 'Existing to remain, or new? Not in this takeoff'],
 ['3', 'No-work areas', 'Hatched: primary suite, existing closet, laundry, existing bath', 'Confirm no trim in these areas'],
 ['4', 'Two rooms named "Bedroom #3"', 'Both 2nd floor bedrooms carry the same label', 'Confirm room names for the order'],
 ['5', 'Windows 3050', 'Not on Advantage program; bedrooms need egress (note 5)', 'Special order 3050, or approve a stock size that meets egress'],
 ['6', 'R01 rear pair 6068', '1F exterior walls are existing', 'Measure jamb depth on site'],
 ['7', 'Bypass closets R09-R11', 'Not on Advantage program', 'Quote slabs + track kits; confirm casing room side only'],
 ['8', 'Pocket R05 slab', 'Slab not on the pocket frame line', 'Pick a 2-panel slab to match'],
 ['9', 'Stair', 'Stair skirt and loft guard sides', 'Confirm skirt board / base along stair and guard'],
 ['10', 'Kitchen', 'Cabinets on 3 walls; no base assumed', 'Confirm any exposed wall needs base'],
 ['11', 'Living / dining perimeter', 'Open plan; wall runs scaled from the plan', 'Field verify before final order'],
 ['12', 'Window trim detail', '4-sided picture frame assumed', '3-sided (stool + apron) saves sticks; confirm'],
 ['13', 'Hardware', 'Note 3: owner selects; Satin Nickel used as default', 'Confirm finish and function'],
]
sheet('RFI', ['#', 'Item', 'Issue', 'Ask'], rfi, [4, 30, 64, 52])

ws = wb.create_sheet('Read Me', 0)
for r in [['RILEY - renovation + 2nd floor addition - MMS trim takeoff (draft)'],
          ['Plan: RILEY_final_06-18-2026, sheet A-3 (PDF page 5): 1st and 2nd floor plans, door and window schedules, wall legend.'],
          ['Scope: renovated and new areas only. Hatched no-work areas, carport and porch excluded.'],
          ['Handing: MMS rule. Stand with your back to the hinge jamb: door swings open to your left = LH, right = RH.'],
          ['Waste: 10% on base and loose casing. Base in 16\' sticks, casing in 17\' sticks. Casing sets: 1 set trims both sides of 1 door up to 3/0.'],
          ['Prices: MMS Advantage sheets 2-18-26, Good tier. REVIEW lines carry no price.'],
          ['Room sizes: labeled sizes where shown, else scaled (1F 25 px/ft, 2F 32.5 px/ft from the 47\'-1 1/2" overall). About +/-1 ft per room. Rough estimate, not a final quote.'],
          ['Draft for staff review. Nothing has been sent or imported.']]: ws.append(r)
ws.column_dimensions['A'].width = 130; ws['A1'].font = Font(bold=True, size=13)
wb.save(OUT)
print('base net', round(net_tot, 1), 'gross', round(base_gross, 1), 'sticks', base_sticks)
print('sets', sets, 'sides', sides_std, 'loose doors', round(loose, 1), 'win4', round(win4, 1), 'c4', c4, 'c3', c3, 'priced', round(priced, 2))
for r in base_rows: print(r[1], r[3], r[5], r[6])
