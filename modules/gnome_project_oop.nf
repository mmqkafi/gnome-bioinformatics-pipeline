
process gnome{

	input: 
	path f
	path scr

	output:
	path "out_gnome.txt"
		

	script:
	"""
		
	python3  $scr  > out_gnome.txt
	"""

}
