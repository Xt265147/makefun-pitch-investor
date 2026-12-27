"""Chase & Co pitched to the AI Investor: funded, 84 out of 100."""
from pathlib import Path

text = """Chase & Co. Polite, persistent invoice-chasing for tradespeople: we send the reminders they hate sending, escalating tone weekly, until the bill is paid.
Who pays: Plumbers, electricians and builders with unpaid invoices; they pay today because every week late is cash they already earned.
Price: 9% of whatever we recover, nothing if we recover nothing
My job in it: I write every reminder, track replies, and decide when polite becomes firm.
The Investor, 71 out of 100 so far: Who sends the reminder when the client replies that the job was not finished, and does the agent stop there?
I answered: I do, and no: a disputed job pauses the chase, not ends it. I ask the client for one photo or one sentence on what is unfinished, send it to the tradesperson the same day, and restart the clock once they reply. Disputes are where bills go to die; we keep them warm instead.
The Investor, 84 out of 100: Nine percent on what comes back is a price a plumber can check against his own bank statement."""
out = Path("/output/entry.txt")
out.parent.mkdir(parents=True, exist_ok=True)
out.write_text(text + "\n", encoding="utf-8")
