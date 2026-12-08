{% extends "buses/base.html" %}
{% block title %}View Buses{% endblock %}
{% block content %}
<section class="page-heading heading-row">
    <div>
        <span class="eyebrow">FLEET DIRECTORY</span>
        <h1>All Buses</h1>
        <p>View and manage the buses registered in the system.</p>
    </div>
    <a class="button primary" href="{% url 'add_bus' %}">+ Add Bus</a>
</section>
<section class="table-card">
    {% if buses %}
    <div class="table-wrap">
        <table>
            <thead>
                <tr><th>Sl. No.</th><th>Bus Number</th><th>Route</th><th>Driver Name</th><th>Capacity</th><th>Actions</th></tr>
            </thead>
            <tbody>
                {% for bus in buses %}
                <tr>
                    <td>{{ forloop.counter }}</td>
                    <td class="bus-number">{{ bus.bus_number }}</td>
                    <td>{{ bus.route }}</td>
                    <td>{{ bus.driver_name }}</td>
                    <td>{{ bus.capacity }}</td>
                    <td class="table-actions">
                        <a class="action-link edit" href="{% url 'edit_bus' bus.pk %}">Edit</a>
                        <a class="action-link delete" href="{% url 'delete_bus' bus.pk %}">Delete</a>
                    </td>
                </tr>
                {% endfor %}
            </tbody>
        </table>
    </div>
    {% else %}
    <div class="empty-state">
        <div class="empty-icon">🚌</div>
        <h2>No buses added yet</h2>
        <p>Start by adding the first bus record to the system.</p>
        <a class="button primary" href="{% url 'add_bus' %}">Add First Bus</a>
    </div>
    {% endif %}
</section>
{% endblock %}
