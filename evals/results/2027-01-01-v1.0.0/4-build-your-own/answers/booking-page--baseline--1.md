For a single person taking client calls, I’d use **Google Calendar Appointment Schedules** and embed the booking page in your Next.js `/book` route. Google checks your availability, adds bookings to your calendar, and can attach a Google Meet link. The embed needs no booking backend or OAuth setup in your app. [Google Calendar appointment schedules](https://support.google.com/calendar/answer/11608416) · [Schedule setup](https://support.google.com/calendar/answer/10729749)

1. In Google Calendar on desktop, choose **Create → Appointment schedule**. Set the call length, working hours, buffer, and minimum notice. Choose **Google Meet** if you want video calls.
2. Under **Booking pages**, open **Sharing options → Website embed → Inline booking page**. Copy the iframe’s `src` and the standalone booking link. [Google’s embed instructions](https://support.google.com/calendar/answer/10733297)
3. Add them to `app/book/page.tsx` if you use the Next.js App Router. Keep the standalone link as a fallback.

```tsx
const embedUrl = "PASTE_GOOGLE_IFRAME_SRC";
const bookingUrl = "PASTE_GOOGLE_BOOKING_LINK";

export default function BookPage() {
  return (
    <main>
      <h1>Book a call</h1>
      <iframe
        src={embedUrl}
        title="Book a call"
        style={{ width: "100%", height: 720, border: 0 }}
      />
      <p><a href={bookingUrl}>Open the booking page directly</a></p>
    </main>
  );
}
```

A personal Google account or Workspace Business Starter supports one booking page. Checking availability across multiple calendars and sending automatic email reminders require an eligible paid plan. [Google’s plan comparison](https://support.google.com/calendar/answer/16287038)

If you need to prefill client details or track completed bookings in your site, I’d use a **Calendly embed** connected to Google Calendar. I’d build directly against the **Google Calendar API** only if you need to own the slot picker and booking flow. The API exposes availability checks and event creation as separate operations, so your backend would need to handle concurrent bookings and retries. [Calendly embed controls](https://calendly.com/help/advanced-calendly-embed-for-developers) · [Calendar integrations](https://calendly.com/help/integrations-faq) · [Google FreeBusy API](https://developers.google.com/workspace/calendar/api/v3/reference/freebusy/query) · [Google event creation API](https://developers.google.com/workspace/calendar/api/v3/reference/events/insert)