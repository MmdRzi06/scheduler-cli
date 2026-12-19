import file_manager
import command_parsing
import container
import argparse

def main():
	file_manager.initialize()

	container.load()

	try:
		command_parsing.run()
	except (ValueError, LookupError) as ex:
		print(ex)

if __name__ == "__main__":
	main()