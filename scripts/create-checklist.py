from pathlib import Path
from reportlab.pdfgen import canvas
from reportlab.lib.colors import HexColor
from reportlab.lib.styles import ParagraphStyle
from reportlab.platypus import Paragraph
from pypdf import PdfReader

import argparse
parser=argparse.ArgumentParser(description='Create the one-page printable family setup checklist.')
parser.add_argument('--output',type=Path,default=Path(__file__).resolve().parent.parent/'family-setup-checklist.pdf')
args=parser.parse_args()
DEST=args.output
DEST.parent.mkdir(parents=True,exist_ok=True)
W,H=612,792
INK=HexColor('#203e31'); BODY=HexColor('#35433b'); MUTED=HexColor('#5b675e'); LINE=HexColor('#ced5c8')
c=canvas.Canvas(str(DEST),pagesize=(W,H),pageCompression=1)
c.setTitle('Little Boundaries - Family Device Setup Checklist')
c.setAuthor('Little Boundaries')
c.setSubject('One-page printable checklist for child accounts, Family Sharing, Screen Time, and optional device restrictions')
c.setCreator('Little Boundaries')
style=ParagraphStyle('body',fontName='Helvetica',fontSize=10,leading=13.2,textColor=BODY)
small=ParagraphStyle('small',parent=style,fontSize=8.3,leading=11,textColor=MUTED)
y=H-40
c.setFillColor(INK);c.setFont('Helvetica-Bold',10);c.drawString(40,y,'LITTLE BOUNDARIES');y-=33
c.setFont('Times-Roman',28);c.drawString(40,y,'Your family device setup checklist');y-=21
c.setFillColor(MUTED);c.setFont('Helvetica',10);c.drawString(40,y,'For your child\'s iPhone or iPad. Print, check off, and keep handy.');y-=27
c.setFont('Helvetica',9);c.drawString(40,y,'Device: __________________________________    Date: __________________');y-=22

def paragraph(text,x=40,width=532,sty=style,gap=0):
 global y
 p=Paragraph(text,sty);_,height=p.wrap(width,700)
 p.drawOn(c,x,y-height);y-=height+gap

def heading(number,title):
 global y
 y-=9
 c.setStrokeColor(LINE);c.setLineWidth(.6);c.line(40,y,572,y);y-=21
 c.setFillColor(INK);c.setFont('Helvetica-Bold',11)
 c.drawString(40,y,f'{number}. {title}');y-=9

def check(text):
 global y
 p=Paragraph(text,style);_,height=p.wrap(510,700)
 c.setStrokeColor(HexColor('#5b6d5c'));c.setLineWidth(.8);c.rect(41,y-10,8,8,fill=0,stroke=1)
 p.drawOn(c,61,y-height);y-=height+8

heading(1,'Their own account and your family group')
paragraph('Already have an Apple Account for your child? Keep it and skip account creation.',sty=small,gap=8)
check('If needed, create their account with their <b>correct birthday</b> for age-based safeguards. Choose an iCloud email address they can grow with.')
check('Confirm their account is in your <b>Family Sharing</b> group and signed in on their iPhone or iPad.')
heading(2,'Everyday limits and parent approvals')
check('Set <b>Screen Time</b> content limits and a routine that fits your child. Protect the settings with a passcode your child does not know.')
check('Review <b>Ask to Buy</b> for eligible app downloads and purchases. App approvals and requests for more screen time are separate.')
heading(3,'Optional: extra device restrictions with Little Boundaries')
paragraph('The Mac app is in development; a public download is not available yet. Use this section when a suitable release is available.',sty=small,gap=8)
# A compact, high-contrast warning prints clearly without a filled background.
warning='Initial supervision ERASES an unsupervised iPhone or iPad. Have a current backup and recovery plan. Proceed only after explicit confirmation.'
p=Paragraph('<b>'+warning+'</b>',ParagraphStyle('warn',parent=style,fontSize=9.2,leading=12,textColor=HexColor('#6e3624')))
_,wh=p.wrap(510,700)
c.setStrokeColor(HexColor('#b58d72'));c.setLineWidth(.8);c.rect(40,y-wh-14,532,wh+14,fill=0,stroke=1)
p.drawOn(c,51,y-wh-7);y-=wh+25
check('On your Mac, install <b>Apple Configurator</b>. Create or import your family supervision identity and securely back up its encrypted export.')
check('Review supported restrictions, then prepare the device if needed and install your chosen profile. Restoring an old backup can affect supervision.')
heading(4,'Test together and revisit as they grow')
check('Update family devices and add a parent or guardian to your child\'s contacts.')
check('Try an eligible app request, a request for more screen time, and any restrictions you set. Confirm that you can receive and respond to requests.')
check('Agree on family habits. Revisit settings as your child\'s needs and independence grow.')
assert y>96,('Content is too low',y)
# Footer is pinned for dependable printing and a clear route to updated instructions.
c.setStrokeColor(LINE);c.line(40,84,572,84)
y=74
paragraph('<link href="https://littleboundaries.app/iphone-ipad-parental-controls.htm" color="#285844"><b>Full instructions and current availability: littleboundaries.app</b></link>',sty=small,gap=3)
paragraph('Apple references: <link href="https://support.apple.com/en-us/102617" color="#285844">Child accounts</link> | <link href="https://support.apple.com/en-us/108806" color="#285844">Screen Time</link> | <link href="https://support.apple.com/en-us/105055" color="#285844">Ask to Buy</link>. Guidance checked November 3, 2026.',sty=small,gap=3)
paragraph('Features vary by software, age, and region. Settings help reduce risk; they do not guarantee safety.',sty=small)
c.showPage();c.save()
r=PdfReader(DEST)
assert len(r.pages)==1
assert 'Family Sharing' in r.pages[0].extract_text()
print(f'Created one US Letter page: {DEST} ({DEST.stat().st_size:,} bytes)')
