import streamlit as st
from datetime import date, datetime
from expenses.logic import (
    add_expense,
    list_expenses,
    summary_by_category,
    update_expense_logic,
    delete_expense_logic,
    archive_expenses,
)

# Define default categories
DEFAULT_CATEGORIES = ["","food", "travel", "groceries", "utilities", "entertainment", "healthcare", "shopping", "other"]

# Page configuration
st.set_page_config(
    page_title="Expense Tracker",
    page_icon="💰",
    layout="wide",
    initial_sidebar_state="expanded",
)

st.title("💰 Personal Expense Tracker")



# Create tabs for different operations
tab1, tab2, tab3, tab4, tab5, tab6 = st.tabs(
    ["Add Expense", "View Expenses", "Update Expense", "Delete Expense", "Summary", "Archive"]
)

# ==================== TAB 1: ADD EXPENSE ====================
with tab1:
    st.header("➕ Add New Expense")
    
    # Create a form for better state management
    with st.form("add_expense_form",clear_on_submit=True):
        col1, col2 = st.columns(2)
        
        with col1:
            amount = st.number_input(
                "Amount ($)",
                #min_value=0.01,
                #step=0.01,
                format="%.2f",
                help="Enter the expense amount"
            )
            
            category = st.selectbox(
                "Category",
                options=DEFAULT_CATEGORIES,
                help="Select an expense category"
            )
        
        with col2:
            expense_date = st.date_input(
                "Date",
                value=date.today(),
                help="Select the date of the expense"
            )
            
            note = st.text_area(
                "Note (optional)",
                placeholder="Add any additional details...",
                height=100
            )
        
        submit_button = st.form_submit_button("✅ Add Expense", use_container_width=True)
    
    if submit_button:
        try:
            if not amount or amount <= 0:
                st.error("❌ Amount must be greater than 0")
            elif not category or category.strip() == "":
                st.error("❌ Category is required")
            else:
                exp = add_expense(amount, category, expense_date, note or None)
                st.success(f"✅ Expense added successfully!\n{exp}")
                st.balloons()
        except ValueError as e:
            st.error(f"❌ Error: {str(e)}")
        except Exception as e:
            st.error(f"❌ An unexpected error occurred: {str(e)}")


# ==================== TAB 2: VIEW EXPENSES ====================
with tab2:
    st.header("📋 View Expenses")
    with st.form("view_expense_form",clear_on_submit=True):
        col1, col2 = st.columns(2)
    
        with col1:
            start_date = st.date_input("Start Date (optional)", value=None, key="view_start")
    
        with col2:
            end_date = st.date_input("End Date (optional)", value=None, key="view_end")
    
        filter_button = st.form_submit_button("🔍 Filter Expenses", use_container_width=True)
    
    if filter_button:
        try:
            expenses = list_expenses(start_date, end_date)
        
            if not expenses:
                st.info("📭 No expenses found for the selected date range.")
            else:
                # Create a formatted table
                st.subheader(f"Found {len(expenses)} expense(s)")
            
                # Display as table
                data_to_display = []
                for exp in expenses:
                    data_to_display.append({
                        "Date": exp["when"],
                        "Category": exp["category"].title(),
                        "Amount": f"${exp['amount']:.2f}",
                        "Note": exp["note"] or "-"
                    })
            
                st.dataframe(data_to_display, use_container_width=True)
            
                # Summary for filtered expenses
                total = sum(exp["amount"] for exp in expenses)
                st.info(f"💵 Total: ${total:.2f}")
            
                # Reset button
                if st.button("🔄 Reset", use_container_width=True, key="view_reset_btn"):
                    st.rerun()
        except Exception as e:
            st.error(f"❌ Error loading expenses: {str(e)}")




# ==================== TAB 3: UPDATE EXPENSE ====================
with tab3:
    st.header("✏️ Update Expense")
    
    with st.form("update_expense_form", clear_on_submit=True):
        col1, col2 = st.columns(2)
        
        with col1:
            st.subheader("Find Expense to Update")
            lookup_category = st.selectbox(
                "Category (to find)",
                options=DEFAULT_CATEGORIES,
                help="Select the category of the expense you want to update",
                key="lookup_cat"
            )
            
            lookup_date = st.date_input(
                "Date (to find)",
                value=date.today(),
                help="Select the date of the expense you want to update",
                key="lookup_date"
            )
        
        with col2:
            st.subheader("New Values")
            new_amount = st.number_input(
                "New Amount ($)",
                min_value=0.01,
                step=0.01,
                format="%.2f",
                help="Enter the new amount",
                key="new_amt"
            )
            
            new_category = st.selectbox(
                "New Category",
                options=DEFAULT_CATEGORIES,
                help="Select the new category",
                key="new_cat"
            )
            
            new_note = st.text_area(
                "New Note (optional)",
                placeholder="Add any additional details...",
                height=80,
                key="new_note"
            )
        
        submit_button = st.form_submit_button("✅ Update Expense", use_container_width=True)
    
    if submit_button:
        try:
            if not lookup_category or lookup_category.strip() == "":
                st.error("❌ Current category is required to find the expense")
            elif not new_amount or new_amount <= 0:
                st.error("❌ New amount must be greater than 0")
            elif not new_category or new_category.strip() == "":
                st.error("❌ New category is required")
            else:
                updated_exp = update_expense_logic(
                    lookup_category,
                    lookup_date,
                    new_amount,
                    new_category,
                    lookup_date,
                    new_note or None
                )
                st.success(f"✅ Expense updated successfully!\n{updated_exp}")
                st.balloons()
        except ValueError as e:
            st.error(f"❌ Error: {str(e)}")
        except Exception as e:
            st.error(f"❌ An unexpected error occurred: {str(e)}")




# ==================== TAB 4: DELETE EXPENSE ====================
with tab4:
    st.header("🗑️ Delete Expense")
    
    # # Clear errors when returning to this tab from another tab
    # if st.session_state.current_tab is not None and st.session_state.current_tab != "delete":
    #     st.session_state.current_tab = "delete"
    #     st.rerun()
    
    # # Track that we're on the delete tab
    # st.session_state.current_tab = "delete"
    
    st.warning("⚠️ This action cannot be undone!")
    
    with st.form("delete_expense_form",  clear_on_submit=True):
        col1, col2 = st.columns(2)
        
        with col1:
            del_category = st.selectbox(
                "Category",
                options=DEFAULT_CATEGORIES,
                help="Select the category of the expense to delete",
                key="del_cat"
            )
        
        with col2:
            del_date = st.date_input(
                "Date",
                value=date.today(),
                help="Select the date of the expense to delete",
                key="del_date"
            )
        
        submit_button = st.form_submit_button("🗑️ Delete Expense", use_container_width=True, type="secondary")
    
    if submit_button:
        try:
            if not del_category or del_category.strip() == "":
                st.error("❌ Category is required")
            else:
                result = delete_expense_logic(del_category, del_date)
                st.success(f"✅ {result}")
        except ValueError as e:
            st.error(f"❌ Error: {str(e)}")
        except Exception as e:
            st.error(f"❌ An unexpected error occurred: {str(e)}")


# ==================== TAB 5: SUMMARY ====================
with tab5:
    st.header("📊 Expense Summary")
    
    with st.form("summary_form", clear_on_submit=True):
        col1, col2 = st.columns(2)
        
        with col1:
            summary_start = st.date_input("Start Date (optional)", value=None, key="summary_start")
        
        with col2:
            summary_end = st.date_input("End Date (optional)", value=None, key="summary_end")
        
        submit_button = st.form_submit_button("📊 Generate Summary", use_container_width=True)
    
    if submit_button:
        try:
            totals, total = summary_by_category(summary_start, summary_end)
            
            if not totals:
                st.info("📭 No expenses found for the selected period.")
            else:
                st.subheader("Breakdown by Category")
                
                # Display as bar chart
                st.bar_chart(totals)
                
                # Display as table
                summary_data = []
                for category, amount in sorted(totals.items(), key=lambda x: x[1], reverse=True):
                    percentage = (amount / total * 100) if total > 0 else 0
                    summary_data.append({
                        "Category": category.title(),
                        "Amount": f"${amount:.2f}",
                        "Percentage": f"{percentage:.1f}%"
                    })
                
                st.dataframe(summary_data, use_container_width=True)
                
                # Total
                st.metric("Total Expenses", f"${total:.2f}")
                
                # Reset button
                if st.button("🔄 Reset", use_container_width=True, key="summary_reset_btn"):
                    st.rerun()
        except Exception as e:
            st.error(f"❌ Error generating summary: {str(e)}")




# ==================== TAB 6: ARCHIVE ====================
with tab6:
    st.header("📦 Archive Expenses")
    
    st.info("📌 Archive your current expenses file to create a backup with a timestamp. The current file will be moved to the 'temp' folder.")
    
    col1, col2 = st.columns([2, 1])
    
    with col1:
        st.markdown("### Archive Current Expenses")
        st.markdown("Click the button below to archive your current expenses file. This will:")
        st.markdown("- Move the current `expenses.csv` to the `temp` folder")
        st.markdown("- Name it with a timestamp: `expenses_YYYY-MM-DD_HHMMSS.csv`")

    with col2:
        with st.form("archive_expense_form"):
            submit_button = st.form_submit_button("📦 Archive Now", use_container_width=True, type="secondary")
    
    if submit_button:
  
        try:
            dest = archive_expenses()
            st.success(f"✅ Expenses archived successfully!\n📁 Location: {dest}")
            st.info(f"File saved to: `{dest}`")
           
        except FileNotFoundError as e:
            st.error(f"❌ Error: {str(e)}")
           
        except Exception as e:
            st.error(f"❌ An unexpected error occurred: {str(e)}")
            
    
    st.divider()
    
    st.subheader("📋 Archive Information")
    st.markdown("""
    **What is archiving?**
    - Archiving creates a backup of your current expenses file
    - The file is moved to the `temp` folder with a timestamp

    
    **When should you archive?**
    - At the end of each month or quarter
    - Before making significant changes to your expense tracker
    - To organize historical expense data
    """)




# Footer
st.divider()
st.markdown(
    """
    <div style='text-align: center; color: gray; font-size: 12px;'>
    💰 Personal Expense Tracker | Created with Streamlit
    </div>
    """,
    unsafe_allow_html=True,
)
