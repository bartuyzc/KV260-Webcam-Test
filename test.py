import cv2

def main():

	cap = cv2.VideoCapture(0)  # 0 = /dev/video0
	
	if not cap.isOpened():
	    print("Cannot open camera")
	    return
	
	print("press q to exit")
	
	
	while True:
	    ret, frame = cap.read()
	    if not ret:
	        print("Can't receive frame")
	        break
	    
	    gray_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
	    
	    cv2.imshow("USB Camera", gray_frame)
	
	    if cv2.waitKey(1) & 0xFF == ord('q'):
	        break
	
	cap.release()
	cv2.destroyAllWindows()

if __name__ == "__main__":
	main()
