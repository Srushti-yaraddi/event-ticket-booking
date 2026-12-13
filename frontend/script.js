
const API_URL = "http://127.0.0.1:8000";

// Display all events
async function loadEvents() {
    const eventList = document.getElementById("event-list");

    try {
        const response = await fetch(`${API_URL}/api/events/`);

        if (!response.ok) {
            throw new Error("Unable to load events");
        }

        const events = await response.json();

        eventList.innerHTML = "";

    

            
events.forEach(event => {

    const card = document.createElement("div");
    card.className = "event-card";

    card.innerHTML = `
        <h3>${event.name}</h3>
        <p>Event ID: ${event.id}</p>
        <p>Venue: ${event.venue}</p>
        <p>Category: ${event.category}</p>
        <p>Date: ${event.date_time}</p>
        <p>Price: ₹${event.ticket_price}</p>
        <p>Available Seats: ${event.available_seats}</p>

        <button type="button"
            onclick="selectEvent(${event.id})">
            Book Now
        </button>
    `;

    const editButton = document.createElement("button");
    editButton.textContent = "Edit Event";

    editButton.addEventListener("click", () => {
        document.getElementById("edit-event-id").value = event.id;
        document.getElementById("edit-event-code").value = event.event_code;
        document.getElementById("edit-event-name").value = event.name;
        document.getElementById("edit-event-venue").value = event.venue;
        document.getElementById("edit-event-category").value = event.category;
        document.getElementById("edit-event-date").value =
            event.date_time.substring(0, 16);
        document.getElementById("edit-event-price").value = event.ticket_price;
        document.getElementById("edit-event-seats").value = event.available_seats;

        document.getElementById("edit-event")
            .scrollIntoView({ behavior: "smooth" });
    });

    card.appendChild(editButton);
    eventList.appendChild(card);

});


        if (events.length === 0) {
            eventList.textContent = "No events available.";
        }

    } catch (error) {
        eventList.textContent =
            "Unable to load events. Please check backend.";
        console.error(error);
    }
}

// Select an event
function selectEvent(id) {
    document.getElementById("event_id").value = id;

    document.getElementById("booking")
        .scrollIntoView({ behavior: "smooth" });
}

// Search events
document.getElementById("search")
    .addEventListener("input", function () {

        const searchText = this.value.toLowerCase();

        document.querySelectorAll(".event-card").forEach(card => {
            card.style.display =
                card.textContent.toLowerCase().includes(searchText)
                ? "block"
                : "none";
        });
    });
// View Bookings button
document.getElementById("load-bookings")
    .addEventListener("click", loadBookings);


async function loadBookings() {
    const bookingList = document.getElementById("booking-list");

    bookingList.innerHTML = "Loading bookings...";

    try {
        const response = await fetch(`${API_URL}/api/bookings/`);

        if (!response.ok) {
            throw new Error("Failed to load bookings");
        }

        const bookings = await response.json();

        bookingList.innerHTML = "";

        if (bookings.length === 0) {
            bookingList.textContent = "No bookings found.";
            return;
        }

        bookings.forEach(booking => {
            const div = document.createElement("div");
            div.className = "booking-card";

            div.innerHTML = `
                <h3>Booking ID: ${booking.id}</h3>
                <p>Event ID: ${booking.event_id}</p>
                <p>Tickets: ${booking.tickets}</p>
                <p>Total Price: ₹${booking.total_price}</p>
                <p>Booking Date: ${booking.booking_date}</p>
                <p>Status: ${booking.status}</p>
                <button
    onclick="cancelBooking(${booking.id})"
    ${booking.status === "cancelled" ? "disabled" : ""}>
    ${booking.status === "cancelled" ? "Cancelled" : "Cancel Booking"}
</button>
            `;

            bookingList.appendChild(div);
        });

    } catch (error) {
        bookingList.textContent = "Error loading bookings.";
        console.error("Booking error:", error);
    }
}

// Cancel Booking
async function cancelBooking(bookingId) {

    const confirmed = confirm(
        "Are you sure you want to cancel this booking?"
    );

    if (!confirmed) return;

    try {
        const response = await fetch(
            `${API_URL}/api/bookings/${bookingId}`,
            {
                method: "DELETE"
            }
        );

        if (!response.ok) {
            throw new Error("Unable to cancel booking");
        }

        alert("Booking cancelled successfully!");

        loadBookings();

    } catch (error) {
        alert("Error cancelling booking.");
        console.error(error);
    }
}


// Add New Event
document.getElementById("add-event-form")
    .addEventListener("submit", async function(event) {

        event.preventDefault();

        const eventData = {
            event_code: document.getElementById("event_code").value,
            name: document.getElementById("event_name").value,
            venue: document.getElementById("event_venue").value,
            category: document.getElementById("event_category").value,
            date_time: document.getElementById("event_date").value,
            ticket_price: document.getElementById("event_price").value,
            available_seats: parseInt(
                document.getElementById("event_seats").value
            )
        };

        const message = document.getElementById("add-event-message");

        try {
            const response = await fetch(`${API_URL}/api/events/`, {
                method: "POST",
                headers: {
                    "Content-Type": "application/json"
                },
                body: JSON.stringify(eventData)
            });

            const result = await response.json();

            if (!response.ok) {
                throw new Error(JSON.stringify(result));
            }

            message.textContent = "Event added successfully!";
            message.style.color = "green";

            document.getElementById("add-event-form").reset();

            loadEvents();

        } catch (error) {
            message.textContent = "Error adding event. Check details.";
            message.style.color = "red";
            console.error("Add event error:", error);
        }
    });
// Update Event
document.getElementById("edit-event-form")
    .addEventListener("submit", async function(event) {

        event.preventDefault();

        const eventId = document.getElementById("edit-event-id").value;

        const updatedEvent = {
            event_code: document.getElementById("edit-event-code").value,
            name: document.getElementById("edit-event-name").value,
            venue: document.getElementById("edit-event-venue").value,
            category: document.getElementById("edit-event-category").value,
            date_time: document.getElementById("edit-event-date").value,
            ticket_price: document.getElementById("edit-event-price").value,
            available_seats: parseInt(
                document.getElementById("edit-event-seats").value
            )
        };

        const message = document.getElementById("edit-event-message");

        try {
            const response = await fetch(`${API_URL}/api/events/${eventId}`, {
                method: "PUT",
                headers: {
                    "Content-Type": "application/json"
                },
                body: JSON.stringify(updatedEvent)
            });

            const result = await response.json();

            if (!response.ok) {
                throw new Error(JSON.stringify(result));
            }

            message.textContent = "Event updated successfully!";
            message.style.color = "green";

            loadEvents();

        } catch (error) {
            message.textContent = "Error updating event. Check the details.";
            message.style.color = "red";

            console.error("Update error:", error);
        }
    });

// Update Event
document.getElementById("edit-event-form")
    .addEventListener("submit", async function(event) {

        event.preventDefault();

        const eventId = document.getElementById("edit-event-id").value;

        const updatedEvent = {
            event_code: document.getElementById("edit-event-code").value,
            name: document.getElementById("edit-event-name").value,
            venue: document.getElementById("edit-event-venue").value,
            category: document.getElementById("edit-event-category").value,
            date_time: document.getElementById("edit-event-date").value,
            ticket_price: parseFloat(
                document.getElementById("edit-event-price").value
            ),
            available_seats: parseInt(
                document.getElementById("edit-event-seats").value
            )
        };

        const message = document.getElementById("edit-event-message");

        try {
            const response = await fetch(
                `${API_URL}/api/events/${eventId}`,
                {
                    method: "PUT",
                    headers: {
                        "Content-Type": "application/json"
                    },
                    body: JSON.stringify(updatedEvent)
                }
            );

            const result = await response.json();

            if (!response.ok) {
                throw new Error(JSON.stringify(result));
            }

            message.textContent = "Event updated successfully!";
message.style.color = "green";

document.getElementById("edit-event-form").reset();

await loadEvents();

document.getElementById("events")
    .scrollIntoView({ behavior: "smooth" });

        } catch (error) {
            message.textContent = "Error updating event. Check details.";
            message.style.color = "red";
            console.error("Update error:", error);
        }
    });

// Load events when page opens
loadEvents();
