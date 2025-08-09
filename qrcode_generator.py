import qrcode

print("QR Code Generator v1.0")

def generate_qrcode(data, filename="QR.png"):
	
	# Create QRCode object
	qr = qrcode.QRCode(
		version=1, # Size of the QR code, 1=(21x21)
		error_correction=qrcode.constants.ERROR_CORRECT_H, # High error correction
		box_size=30, # Size of pixels
		border=3 # Border size (in boxes)
	)

	# Add QR data
	qr.add_data(data)
	
	# Generate QR code matrix
	qr.make(fit=True)

	# Generate QR code image
	img = qr.make_image(fill_color="black", back_color="white")

	#Save image
	img.save(filename, dpi=(600, 600))
	
	# Confirmation
	print(f"QR Code saved as {filename}")

generate_qrcode("Example") # Enter data here