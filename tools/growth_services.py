"""Service catalog additions and positioning for the growth studio."""
GROWTH = [
 ('websites','Website redesign & care','Make it easy to book, call or request a quote on mobile. Add ongoing care when you need it.','Find & choose'),
 ('google-business-profile','Local SEO & Google Business Profile','Improve your listings and local service pages. Track the calls and inquiries you can measure.','Find & choose'),
 ('review-management','Review & reputation management','Ask real customers for honest feedback, monitor reviews and draft replies.','Find & choose'),
 ('lead-follow-up','Lead & quote follow-up','Get inquiries to the right person and follow up on unanswered estimates.','Book & respond'),
 ('booking-reminders','Online booking & reminders','Connect your existing scheduler and make it easier to book, reschedule or cancel.','Book & respond'),
 ('ai-receptionist','AI receptionist & missed-call recovery','Cover overflow and after-hours calls, capture details and hand off to staff.','Book & respond'),
 ('crm-automation','CRM setup & workflow automation','Organize contacts, assign new inquiries and make pending quotes easy to spot.','Book & respond'),
 ('social-media-videos','Short-form video production','Turn business footage into captioned Reels, TikToks and Shorts.','Stay in touch'),
 ('email-reactivation','Email marketing & customer reactivation','Bring customers back with relevant, permission-based seasonal reminders and campaigns.','Stay in touch'),
 ('social-media-management','Social media management','Plan, approve and schedule content, then see what people responded to.','Stay in touch'),
]
NEW = [
 ('lead-follow-up','Know who’s waiting for a reply.','For teams that handle inquiries and estimates in several places. Start with one intake source and one follow-up sequence, with clear ownership and a stop when a customer replies.',
 [('Intake and ownership','Route inquiries from an agreed source to the right person and track the next step.'),('Quote reminders','Set the timing and message for eligible pending quotes; stop on reply, close or opt-out.'),('Visibility','See outstanding quotes and response times in a simple report.')],
 ['contractors','plumbers-and-hvac','cleaning-services'],
 [('Do I need a new CRM?','Not necessarily. We start with the tools you already use, then confirm which integrations they support.'),('Can we start with email only?','Yes. SMS is optional, separately scoped and only enabled after consent and provider costs are confirmed.')],['crm-automation','ai-receptionist','websites']),
 ('booking-reminders','Make it easier for customers to reserve a time.','We connect your website to your existing appointment tool where supported. Your staff keeps control of availability, lead times and cancellation rules.',
 [('Mobile booking path','Add a clear booking button and test the path from a phone.'),('Availability rules','Set service lengths, buffers and routing with your team.'),('Reminders and changes','Configure supported confirmation, reminder, reschedule and cancellation options.')],
 ['salons-and-spas','fitness-studios','auto-repair'],
 [('Can I keep my scheduling tool?','Yes when it supports the booking link or integration we need. Any software or message charges are disclosed before setup.')],['websites','ai-receptionist','lead-follow-up']),
 ('crm-automation','Give every inquiry an owner and a next step.','We map one process at a time, configure your existing CRM where practical and give your staff a documented way to handle exceptions.',
 [('Pipeline setup','Define stages, owners, and the details your team actually needs.'),('Workflow setup','Connect an agreed source, assign leads and alert staff when a response is due.'),('Testing and handoff','Try normal and exception cases with test records, then document how to edit or pause the flow.')],
 ['contractors','plumbers-and-hvac','property-management'],
 [('Will you replace our systems?','Only if you request a migration. We start with your current tools and confirm permissions and cost before changeover.')],['automation','lead-follow-up','booking-reminders']),
 ('email-reactivation','Give past customers a useful reason to come back.','Use your permission-based customer list for service reminders, seasonal offers or a simple win-back series. We keep existing suppression lists intact.',
 [('Audience and timing','Choose an eligible segment and a reason to send now.'),('Writing and setup','Draft emails in your voice and configure approved sends in your existing platform.'),('Results','Report on clicks, replies and bookings where attribution is available.')],
 ['salons-and-spas','auto-repair','ecommerce'],
 [('Do you use purchased lists?','No. We use approved first-party audiences, respect unsubscribes and test the campaign before launch.')],['newsletters','review-management','social-media-management']),
]
def expand_services(services):
    by_slug = {s['slug']:s for s in services}
    for slug,lede,intro,includes,industries,faqs,related in NEW:
        title = next(row[1] for row in GROWTH if row[0] == slug)
        group = next(row[3] for row in GROWTH if row[0] == slug)
        short = next(row[2] for row in GROWTH if row[0] == slug)
        services.append(dict(slug=slug,name=title,group=group,short=short,lede=lede,intro=intro,includes=includes,good_for=industries,faqs=faqs,related=related))
    for slug,title,short,_ in GROWTH:
        if slug in by_slug:
            by_slug[slug].update(name=title,short=short)
    by_slug['websites']['faqs'][1] = ('Can you redesign my current site?','Yes. We can preserve useful content and set redirects where needed. Search performance is not guaranteed.')
    by_slug['google-business-profile']['includes'].append(('Local website improvements','Review priority service and location pages, then agree practical updates and a baseline for measurable inquiries. Rankings are not guaranteed.'))
    by_slug['ai-receptionist']['includes'].append(('After-hours pilot','We test overflow routing and staff handoff before enabling it. Any phone or SMS charges are separate and agreed upfront.'))
    by_slug['review-management']['includes'].append(('Honest reviews only','Ask customers consistently without screening by sentiment, offering incentives or writing reviews for them.'))
    by_slug['social-media-videos']['intro'] = 'Send us approved footage, photos, product shots or a screen recording. We plan the story, edit and caption the clips, and deliver vertical versions for the channels you choose. Add scheduling if you want help publishing.'
