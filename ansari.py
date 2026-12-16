df = load_data()
 if df.empty:
 print("No data available for charts.")
   
 return
   
 df["Revenue"] = (
 pd.to_numeric(df["Price_Per_Night"], errors="coerce").fillna(0) *
 pd.to_numeric(df["Nights"], errors="coerce").fillna(0)
 )
   
 print("1. Revenue by booking")
 print("2. Bookings by room type")
 choice = input("Choose chart: ").strip()
   if choice == "1":
 df.plot(x="Booking_ID", y="Revenue", kind="bar", legend=False)
 plt.ylabel("Revenue (Rs.)")
 plt.title("Revenue by Booking")

 elif choice == "2":

 df["Room_Type"].value_counts().plot(kind="bar")
 plt.ylabel("Number of Bookings")
 plt.title("Bookings by Room Type")

 else:
 print("Invalid chart choice.")

 return

 plt.tight_layout()
 plt.show()

def main():
 while True:
 print("\n" + "=" * 46)
 print(" HOTEL MANAGEMENT SYSTEM")
 print("=" * 46)
 print("1. Add Booking")
 print("2. Search Booking")
 print("3. Display All Bookings")
 print("4. Update Booking")
 print("5. Delete Booking")
 print("6. Data Analysis")
 print("7. Data Visualisation")
 print("0. Exit")
 choice = input("Enter your choice: ").strip()


 if choice == "1":
 add_booking()
 elif choice == "2":
 search_booking()
 elif choice == "3":
 display_bookings()
 elif choice == "4":
 update_booking()
 elif choice == "5":
 delete_booking()
 elif choice == "6":
 analyse_data()
 elif choice == "7":
 visualise_data()
 elif choice == "0":
 print("Thank you for using Hotel Management System.")

 break

 else:
 print("Invalid choice. Please select from the menu.")

if __name__ == "__main__":
 main()
