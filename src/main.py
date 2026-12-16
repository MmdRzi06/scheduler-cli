import container
import command_parsing

def main():
	args = command_parsing.parser.parse_args()

	try:
		args.func(args)
	except Exception as ex:
		print(ex)
		

if __name__ == "__main__":
	main()