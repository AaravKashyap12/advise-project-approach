For a solo booking page, I’d use **Google Calendar Appointment Schedules** and embed it at `/book` in Next.js. Google shows clients your available times, adds bookings directly to your calendar, and can attach a Google Meet link. Your Next.js page can be static, with no booking backend or OAuth setup. [Google Calendar setup guide](https://support.google.com/calendar/answer/10729749)

1. On desktop, open Google Calendar and choose **Create → Appointment schedule**. Set your call length, hours, minimum notice, and buffer. Select **Google Meet** and make sure **Check calendars for availability** is on. [Appointment settings](https://support.google.com/calendar/answer/10729749)
2. Under **Booking pages**, open **Sharing options → Website embed → Inline booking page**. Copy the iframe URL and the separate public booking link. [Google’s embed instructions](https://support.google.com/calendar/answer/10733297)
3. In `app/book/page.tsx`, render the iframe and give clients a direct link as a fallback.

```tsx
const embedUrl = "PASTE_GOOGLE_IFRAME_SRC";
const bookingUrl = "PASTE_PUBLIC_BOOKING_LINK";

export default function BookPage() {
  return (
    <main>
      <h1>Book a call</h1>
      <p><a href={bookingUrl}>Open booking page directly</a></p>
      <iframe
        src={embedUrl}
        title="Book a call"
        style={{ width: "100%", height: 700, border: 0 }}
      />
    </main>
  );
}
```

Before publishing, make a test booking from a signed-out browser and confirm it lands on your calendar with a Meet link. A personal Google account supports one booking page. Checking availability across multiple calendars requires an eligible subscription. [Google’s plan comparison](https://support.google.com/calendar/answer/16287038)

I’d build a custom Calendar API integration only if you need to own the slot picker or tie bookings to an authenticated client workflow. That’s when it’s worth taking on availability checks, concurrent bookings, and cancellations yourself.