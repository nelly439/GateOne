def calculate_rider_wage(deliveries):

	if deliveries < 50:
		deliveries = deliveries * 160
		result = 5000 + deliveries

		return result

	elif deliveries >= 50 and deliveries <= 59:
		deliveries = deliveries * 200
		result = 5000 + deliveries

		return result
	

	elif deliveries >= 60 and deliveries <= 69:
		deliveries = deliveries * 250
		result = 5000 + deliveries

		return result

	if deliveries >= 70:
		deliveries = deliveries * 500
		result = 5000 + deliveries

		return result

