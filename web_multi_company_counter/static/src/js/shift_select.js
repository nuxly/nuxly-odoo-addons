import { patch } from "@web/core/utils/patch";
import { useSubEnv } from "@web/owl2/utils";
import { CompanySelector, SwitchCompanyMenu } from "@web/webclient/switch_company_menu/switch_company_menu";
import { SwitchCompanyItem } from "@web/webclient/switch_company_menu/switch_company_item";

patch(CompanySelector.prototype, {
    /** @returns {boolean} whether a range was actually selected */
    selectRange(fromCompanyId, toCompanyId, companyIds) {
        const fromIndex = companyIds.indexOf(fromCompanyId);
        const toIndex = companyIds.indexOf(toCompanyId);
        if (fromIndex === -1 || toIndex === -1) {
            return false;
        }
        const [start, end] = fromIndex < toIndex ? [fromIndex, toIndex] : [toIndex, fromIndex];
        for (const companyId of companyIds.slice(start, end + 1)) {
            if (this._isCompanyAllowed(companyId) && !this.selectedCompaniesIds.includes(companyId)) {
                this.selectedCompaniesIds.push(companyId);
            }
        }
        return true;
    },
});

patch(SwitchCompanyMenu.prototype, {
    setup() {
        super.setup();
        useSubEnv({
            getVisibleCompanyIds: () => this.visibleCompanies.map((entry) => entry.company.id),
        });
    },
});

patch(SwitchCompanyItem.prototype, {
    /**
     * Click handler of the item's root element, in the capture phase (see shift_select.xml):
     * a shift+click on the checkbox selects the range since the last toggled company.
     * A shift+click on the company name keeps its native behavior (log into the company).
     */
    onShiftClickCapture(ev) {
        if (!ev.shiftKey || !ev.target.closest(".o-checkbox") || !this.isCompanyAllowed) {
            return;
        }
        const companyId = this.props.company.id;
        const fromCompanyId = this.companySelector.lastToggledCompanyId;
        if (
            fromCompanyId &&
            this.companySelector.selectRange(fromCompanyId, companyId, this.env.getVisibleCompanyIds())
        ) {
            // Cancel the browser's own toggle of the checkbox and keep the CheckBox from
            // calling toggleCompany(): otherwise, when the clicked company was already
            // selected, the selection doesn't change, the checkbox isn't re-rendered and
            // stays unchecked on screen while its company is selected.
            ev.preventDefault();
            ev.stopPropagation();
            this.companySelector.lastToggledCompanyId = companyId;
        }
    },

    toggleCompany() {
        super.toggleCompany();
        if (this.isCompanyAllowed) {
            this.companySelector.lastToggledCompanyId = this.props.company.id;
        }
    },
});
